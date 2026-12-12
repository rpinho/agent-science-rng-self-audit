"""F Atlas empirical PSF and control placements, measured independently per band."""
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from scipy.optimize import least_squares, lsq_linear
from scipy.spatial import cKDTree

ROOT = Path(__file__).resolve().parent
ARCH = ROOT/'catalogs/stage1'
NAMES = ['star','LS7954','CatW_SE','LS7942']
COMP = np.array([[78.444805,-25.184464],[78.445614,-25.188683],[78.444466,-25.188434]])


def fit_band(band):
    tile = '0783m258_ac51'
    name = f'{tile}-w{band}-int-3.fits'
    path = ROOT/'cutouts_wise'/name
    url = f'https://irsa.ipac.caltech.edu/ibe/data/wise/allwise/p3am_cdd/07/0783/{tile}/{name}'
    if not path.exists():
        response = requests.get(url,timeout=120); response.raise_for_status(); path.write_bytes(response.content)
    image, header = fits.getdata(path, header=True)
    wcs = WCS(header)
    scale = np.sqrt(abs(np.linalg.det(wcs.pixel_scale_matrix)))*3600
    epochs=pd.read_csv(ARCH/'F_atlas_rows.csv').set_index('band')
    epoch=Time(epochs.loc[band,'mid_obs']).jyear
    star = pd.read_csv(ROOT/'catalogs/hephaistos_gaia_dr4.csv').query("label=='F'").iloc[0]
    dec_2010 = star.dec + (epoch-star.ref_epoch)*star.pmdec/3.6e6
    ra_2010 = star.ra + (epoch-star.ref_epoch)*star.pmra/3.6e6/np.cos(np.deg2rad(star.dec))
    center = np.array(wcs.world_to_pixel_values(ra_2010,dec_2010)); offsets=wcs.all_world2pix(COMP,0)-center
    field = pd.read_csv(ARCH/'F_field.csv',dtype={'cc_flags':str})
    xy = wcs.all_world2pix(field[['ra','dec']].values,0); tree=cKDTree(xy)
    clean = ((field.ext_flg==0)&(field.nb==1)&(field.cc_flags.str[band-1]=='0')&(field[f'w{band}sat']==0)&(field[f'w{band}snr']>=12))
    clean &= abs(field.w1mpro-field.w2mpro)<.35
    isolation=tree.query(xy,k=2)[0][:,1]*scale
    candidates=field[clean & (isolation>14)].sort_values(f'w{band}snr',ascending=False)
    models=[]; radius=14
    for idx, row in candidates.iterrows():
        px,py=xy[idx]; cx,cy=np.rint([px,py]).astype(int)
        box=image[cy-radius:cy+radius+1,cx-radius:cx+radius+1].astype(float)
        if box.shape!=(2*radius+1,)*2 or not np.isfinite(box).all(): continue
        yy,xx=np.indices(box.shape); xx=xx-radius; yy=yy-radius
        sky=np.median(box[np.hypot(xx,yy)>radius]); amp=box.max()-sky
        def residual(par):
            amplitude,dx,dy,sx,sy,rho,bg=par
            ux=(xx-dx)/sx; uy=(yy-dy)/sy
            return (bg+amplitude*np.exp(-.5*(ux**2+uy**2-2*rho*ux*uy)/(1-rho**2))-box).ravel()
        if amp<=0: continue
        fit=least_squares(residual,[amp,px-cx,py-cy,3,3,0,sky],bounds=([0,-4,-4,.6,.6,-.8,-np.inf],[np.inf,4,4,12,12,.8,np.inf]))
        amplitude,dx,dy,sx,sy,rho,bg=fit.x
        if np.hypot(cx+dx-px,cy+dy-py)>1.5 or np.sqrt(np.mean(fit.fun**2))>.12*amplitude: continue
        flux=amplitude*2*np.pi*sx*sy*np.sqrt(1-rho**2)
        zp=[309.540,171.787,31.674,8.363][band-1]*1e6
        models.append(dict(band=band,source=row.designation,sx=sx,sy=sy,cxy=rho*sx*sy,scale=scale,ujy_per_dn=zp*10**(-.4*row[f'w{band}mpro'])/flux,isolation_arcsec=isolation[idx]))
        if len(models)>=40: break
    if len(models)<3: raise ValueError(f'W{band}: only {len(models)} accepted calibrators; no surrogate PSF')
    table=pd.DataFrame(models); sx,sy,cxy,conv=table[['sx','sy','cxy','ujy_per_dn']].median()
    cov=np.array([[sx**2,cxy],[cxy,sy**2]]); prec=np.linalg.inv(cov)
    widths=2*np.sqrt(2*np.log(2)*np.linalg.eigvalsh(cov))*scale
    area=2*np.pi*np.sqrt(np.linalg.det(cov)); radius=round(28/scale)
    def trial(origin,angle,kind,trial_id):
        cx,cy=np.rint(origin).astype(int); yy,xx=np.indices((2*radius+1,)*2); xx=xx+cx-radius; yy=yy+cy-radius
        mask=np.hypot(xx-origin[0],yy-origin[1])<=radius
        xx,yy=xx[mask],yy[mask]; data=image[yy,xx].astype(float)
        if not np.isfinite(data).all(): return None
        theta=np.deg2rad(angle); rot=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
        cols=[]
        for px,py in np.vstack([origin,origin+offsets@rot.T]):
            coords=np.column_stack([xx-px,yy-py]); cols.append(np.exp(-.5*np.einsum('ij,ij->i',coords@prec,coords))/area)
        design=np.column_stack(cols+[np.ones_like(data)]); single=design[:,[0,4]]
        def model(matrix):
            flux=np.linalg.lstsq(matrix,data,rcond=None)[0]
            phys=lsq_linear(matrix,data,bounds=([0]*(len(flux)-1)+[-np.inf],np.inf)).x
            return flux,np.sum((data-matrix@flux)**2),np.sum((data-matrix@phys)**2)
        _,rss0,pos0=model(single); flux,rss,pos=model(design)
        return dict(band=band,kind=kind,trial=trial_id,deg=angle,x=origin[0],y=origin[1],rss_gain=rss0-rss,pos_gain=pos0-pos,**dict(zip(NAMES,flux[:-1]*conv)))
    trials=[trial(center,angle,'target',0) for angle in (0,90,180,270)]
    rng=np.random.default_rng(SEED_BASE+band); centers=[]
    bright=field[f'w{band}snr'].fillna(0)>3; btree=cKDTree(xy[bright]); extent=np.array(image.shape[::-1]);
    for offset in rng.uniform(-600,600,(10000,2)):
        pos=center+offset
        if np.any(pos<radius+1) or np.any(pos>extent-radius-2) or np.linalg.norm(offset)<40: continue
        if btree.query(pos)[0]*scale<30 or any(np.linalg.norm(pos-prior)<2*radius for prior in centers): continue
        result=trial(pos,0,'empty',len(centers)+1)
        if result is not None: centers.append(pos); trials.append(result)
        if len(centers)==80: break
    frame=pd.DataFrame(trials); blanks=frame[frame.kind=='empty']; real=frame.iloc[0]
    if len(blanks)<15: raise ValueError(f'insufficient independent blank placements W{band}')
    stats=dict(band=band,n_cal=len(table),n_empty=len(blanks),epoch=epoch,fwhm_minor=widths[0],fwhm_major=widths[1],beam_pixels=area,angle_pix_deg=np.rad2deg(.5*np.arctan2(2*cxy,sx**2-sy**2)),ujy_per_dn=conv,empty_p=(1+(blanks.pos_gain>=real.pos_gain).sum())/(1+len(blanks)),beats_rotations=bool(real.pos_gain>frame.iloc[1:4].pos_gain.max()),all_positive=bool((real[NAMES]>0).all()))
    for source in NAMES: stats['empty_sd_'+source]=blanks[source].std()
    return table,frame,stats


def save_w3_moments():
    tile = '0783m258_ac51'
    path = ROOT / 'cutouts_wise' / f'{tile}-w3-int-3.fits'
    image, header = fits.getdata(path, header=True)
    wcs = WCS(header)
    scale = np.sqrt(abs(np.linalg.det(wcs.pixel_scale_matrix))) * 3600.0
    epochs = pd.read_csv(ARCH / 'F_atlas_rows.csv').set_index('band')
    epoch = Time(epochs.loc[3, 'mid_obs']).jyear
    star = pd.read_csv(ROOT / 'catalogs/hephaistos_gaia_dr4.csv').query("label=='F'").iloc[0]
    dec_2010 = star.dec + (epoch - star.ref_epoch) * star.pmdec / 3.6e6
    ra_2010 = star.ra + (epoch - star.ref_epoch) * star.pmra / 3.6e6 / np.cos(np.deg2rad(star.dec))
    cx, cy = wcs.world_to_pixel_values(ra_2010, dec_2010)
    ny, nx = image.shape
    yy, xx = np.mgrid[0:ny, 0:nx]
    rr = np.hypot(xx - cx, yy - cy) * scale
    sky = float(np.median(image[(rr >= 30.0) & (rr <= 60.0) & np.isfinite(image)]))
    sub = image - sky
    ra_p, dec_p = wcs.pixel_to_world_values(xx, yy)
    dra = (ra_p - ra_2010) * np.cos(np.deg2rad(dec_2010)) * 3600.0
    ddec = (dec_p - dec_2010) * 3600.0
    rows = []
    for rmax in (6.0, 8.0, 10.0, 13.0):
        mask = (rr <= rmax) & np.isfinite(sub) & (sub > 0)
        w = sub[mask]
        rows.append(dict(
            radius_arcsec=rmax,
            n_pix=int(mask.sum()),
            dra_arcsec=float(np.sum(w * dra[mask]) / np.sum(w)),
            ddec_arcsec=float(np.sum(w * ddec[mask]) / np.sum(w)),
        ))
    pd.DataFrame(rows).to_csv(ARCH / 'F_w3_moments.csv', index=False)


if __name__=='__main__':
    results=[fit_band(band) for band in (1,2,3,4)]
    for name,index in [('calibrators',0),('trials',1)]: pd.concat([row[index] for row in results]).to_csv(ARCH/f'F_psf_{name}.csv',index=False)
    pd.DataFrame([row[2] for row in results]).to_csv(ARCH/'F_psf_summary.csv',index=False)
    save_w3_moments()
