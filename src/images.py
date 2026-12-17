"""Download the chosen Unsplash photos (Unsplash License) and write webp sizes."""
import os, subprocess, sys
from PIL import Image
RAW='/tmp/claude-0/s/128381204745/scratchpad/raw'
OUT='/home/user/conlee-company/site/assets/img'
# name: (unsplash id, cdn path, max width)
IMAGES = {
 'hero-night':      ('6ZshT5udWxs','photo-1693661391267-ad955aeeb564',2400),
 'cranes-dusk':     ('8i19Rm2EFUM','photo-1636714289409-e06a4dfc617c',2400),
 'cranes-sunset':   ('HlAmpNz6nOc','photo-1578052315041-06c7c248b325',1600),
 'crane-sky':       ('53IOrhfTmL8','photo-1759600545537-8673454f73cf',2000),
 'cranes-glass':    ('VoI2jd75M6Q','photo-1599707254554-027aeb4deacd',2000),
 'towers-bw':       ('BIeC4YK2MTA','photo-1591955506264-3f5a6834570a',2400),
 'steel-blue':      ('_Y82jqFIBgw','photo-1563391017873-6e6beab67fed',1600),
 'steel-frame':     ('nhCPOp4A2Xo','photo-1527335988388-b40ee248d80c',1600),
 'cranes-many':     ('exrmAazn6wA','photo-1539788442914-af8df1f9f80d',1600),
 'aerial-site':     ('e5wNc_lj2H4','photo-1541888804692-532ae8a87985',2000),
 'aerial-campus':   ('Y4SnivCDU30','photo-1723107638733-16ef49e5d4de',2000),
 'aerial-urban':    ('7ip4yX5P6Q','photo-1466803136990-7c174b34ff32',1600),
 'aerial-bldg':     ('TBzjhks3G48','photo-1723107638858-331404b1a09a',1600),
 'laydown':         ('kpFClmPZdYQ','photo-1672541298906-4aeb3edd3520',1600),
 'concrete-cols':   ('YybYC5zC1Mk','photo-1712711649566-16c7cfcf341c',1600),
 'rebar-inspect':   ('dSjrv4w1g1Q','photo-1768677903496-becc4be07258',1600),
 'mat-foundation':  ('4xLxkDeiJC0','photo-1640101086894-7d70c3e70179',1600),
 'crew-slab':       ('x-ghf9LjrVg','photo-1541888946425-d81bb19240f5',1600),
 'mixer':           ('QJvSg1fxhgU','photo-1784644579477-3fa2b0af8ac2',1600),
 'dusk-site':       ('j7q-Z9DV3zw','photo-1536895058696-a69b1c7ba34f',1600),
 'crane-top':       ('YNm1fhRIMa8','photo-1655975719898-8f3432eed322',1600),
 'hc-exterior':     ('1c8sj2IO2I4','photo-1586773860418-d37222d8fce3',1600),
 'hc-modern':       ('aMNLYoT2z_I','photo-1587351021821-f871837248c6',1600),
 'hc-or':           ('LPurJnihmQI','photo-1516549655169-df83a0774514',1600),
 'ed-modern':       ('Ucr4Yp-t364','photo-1592280771190-3e2e4d571952',1600),
 'ed-campus':       ('MZxqc6n9qCw','photo-1591123120675-6f7f1aae0e5b',1600),
 'ed-library':      ('n4y3eiQSIoc','photo-1564981797816-1043664bf78d',1600),
 'ind-line':        ('pWUyHVJgLhg','photo-1717386255773-1e3037c81788',1600),
 'ind-plant':       ('7zQgZG8mwe0','photo-1716191299945-4c5b89703971',1600),
 'ind-warehouse':   ('3lkaszxWfGc','photo-1771530789155-b1f03fbf82b5',1600),
 'ind-aerial':      ('WEqfyBt3q_c','photo-1769698631158-c1f42e6281cc',1600),
 'gov-courthouse':  ('8nwM0TyXs7I','photo-1667849921481-9e13c239ee3d',1600),
 'gov-atrium':      ('3aQ4wHQ7YHI','photo-1494476105528-620b211f568d',1600),
 'fed-brick':       ('9qbPV3dvna0','photo-1599725427295-6ed79ff8dbef',1600),
 'fed-hangar':      ('tkn7-_Pc7hk','photo-1649886535045-246644def7d4',1600),
 'dc-corridor':     ('s0XabTAKvak','photo-1580106815433-a5b1d1d53d85',1600),
 'dc-hall':         ('lVZjvw-u9V8','photo-1584169417032-d34e8d805e8b',1600),
 'dc-white':        ('fImCPTZ026U','photo-1784652852605-6945598f2af3',1600),
 'dc-aerial':       ('N9pLLb_M8DQ','photo-1715026323215-a2dbb71272f6',1600),
 'facade-concrete': ('DqV7R-iU4-I','photo-1614595737476-42487331b8a1',1600),
 'facade-gray':     ('Sc5RKXLBjGg','photo-1488972685288-c3fd157d7c7a',1600),
}
EXTRA = {  # already-licensed images from the Big Blue sample library
 'vdc-model': 'https://mechanical.bigblueweb.com/assets/img/cad.webp',
 'plan-review': 'https://mechanical.bigblueweb.com/assets/img/plan-review.webp',
}
def fetch(name, url):
    p=os.path.join(RAW,name)
    if not os.path.exists(p) or os.path.getsize(p)<1000:
        subprocess.run(['curl','-sS','-o',p,url],check=True)
    return p
def main():
    os.makedirs(OUT,exist_ok=True)
    meta={}
    jobs=[]
    for name,(uid,path,w) in IMAGES.items():
        jobs.append((name, f'https://images.unsplash.com/{path}?w={w}&q=82&fm=jpg', w))
    for name,url in EXTRA.items():
        jobs.append((name,url,1600))
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(8) as ex:
        paths=list(ex.map(lambda j: fetch(j[0]+('.webp' if j[1].endswith('.webp') else '.jpg'), j[1]), jobs))
    for (name,url,w),p in zip(jobs,paths):
        im=Image.open(p).convert('RGB')
        W,H=im.size
        im.save(os.path.join(OUT,f'{name}.webp'),'WEBP',quality=74,method=6)
        sm=im.copy(); sm.thumbnail((800,800*H//W))
        sm.save(os.path.join(OUT,f'{name}-800.webp'),'WEBP',quality=72,method=6)
        meta[name]=(W,H)
    import json
    json.dump(meta,open('/home/user/conlee-company/src/imgmeta.json','w'),indent=0)
    print(len(meta),'images')
if __name__=='__main__': main()
