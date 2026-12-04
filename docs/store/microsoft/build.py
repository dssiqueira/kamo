import csv, sys
sys.path.insert(0,'.')
from listing import COMMON, L, SHOTS
ROOT='kamo-store-listing'
LOGOS={'StoreLogo720x1080':'poster-720x1080.png','StoreLogo1080x1080':'box-1080x1080.png','PromoImage1920x1080':'hero-1920x1080.png'}
LOC=['en-us','pt-br','es-es','de-de','fr-fr','ja-jp','ko-kr','zh-cn']
T,P,B='Text','Relative path (or URL to file in Partner Center)','True/False'
rows=[('Description',2,T),('ReleaseNotes',3,T),('Title',4,T),('ShortTitle',5,T),('SortTitle',6,T),('VoiceTitle',7,T),
      ('ShortDescription',8,T),('DevStudio',9,T),('CopyrightTrademarkInformation',12,T),('AdditionalLicenseTerms',13,T)]
for i in range(10): rows.append((f'DesktopScreenshot{i+1}',100+i,P))
for i in range(10): rows.append((f'DesktopScreenshotCaption{i+1}',150+i,T))
for pre,base,cb in [('Mobile',200,250),('Xbox',300,350),('Holographic',400,450)]:
    for i in range(10): rows.append((f'{pre}Screenshot{i+1}',base+i,P))
    for i in range(10): rows.append((f'{pre}ScreenshotCaption{i+1}',cb+i,T))
rows+= [('StoreLogo720x1080',600,P),('StoreLogo1080x1080',601,P),('StoreLogo300x300',602,P),('OverrideLogosForWin10',603,B),
        ('StoreLogoOverride150x150',604,P),('StoreLogoOverride71x71',605,P),('PromoImage1920x1080',606,P),('PromoImage2400x1200',607,P),
        ('XboxBrandedKeyArt584x800',608,P),('XboxTitledHero1920x1080',609,P),('XboxFeaturedPromo1080x1080',610,P),
        ('OptionalPromo358x358',611,P),('OptionalPromo1000x800',612,P),('OptionalPromo414x180',613,P)]
for i in range(20): rows.append((f'Feature{i+1}',700+i,T))
for i in range(11): rows.append((f'MinimumHardwareReq{i+1}',800+i,T))
for i in range(11): rows.append((f'RecommendedHardwareReq{i+1}',850+i,T))
for i in range(7): rows.append((f'SearchTerm{i+1}',900+i,T))
rows.append(('TrailerToPlayAtTopOfListing',999,P))
for i in range(15): rows.append((f'Trailer{i+1}',1000+i,P))
for i in range(15): rows.append((f'TrailerTitle{i+1}',1020+i,T))
for i in range(15): rows.append((f'TrailerThumbnail{i+1}',1040+i,P))

def val(field, loc):
    d=L[loc]
    if field in ('Description','ShortDescription'): return d[field]
    if field.startswith('Feature'):
        i=int(field[7:])-1; return d['Features'][i] if i<len(d['Features']) else ''
    if field.startswith('DesktopScreenshotCaption'):
        i=int(field[24:])-1; return d['Captions'][i] if i<len(d['Captions']) else ''
    if field.startswith('SearchTerm'):
        return d['SearchTerms'][int(field[10:])-1]
    if field.startswith('DesktopScreenshot') or field in LOGOS:
        return default(field)
    return ''
def default(field):
    if field in COMMON: return COMMON[field]
    if field.startswith('DesktopScreenshot') and 'Caption' not in field:
        i=int(field[17:])-1; return f'{ROOT}/screenshots/{SHOTS[i]}' if i<len(SHOTS) else ''
    if field=='OverrideLogosForWin10': return 'False'
    if field in LOGOS: return f'{ROOT}/logos/{LOGOS[field]}'
    return ''

# limits
errs=[]
for loc in LOC:
    d=L[loc]
    if len(d['Description'])>10000: errs.append((loc,'desc'))
    if len(d['ShortDescription'])>270: errs.append((loc,'short',len(d['ShortDescription'])))
    if len(d['Features'])>20 or any(len(f)>200 for f in d['Features']): errs.append((loc,'features'))
    if any(len(c)>200 for c in d['Captions']): errs.append((loc,'caption'))
    if len(d['SearchTerms'])>7 or any(len(t)>30 for t in d['SearchTerms']): errs.append((loc,'terms'))
    words=sum(len(t.split()) for t in d['SearchTerms'])
    if words>21: errs.append((loc,'words',words))
    if 'http' in d['Description'] or 'www.' in d['Description']: errs.append((loc,'url'))
    print(loc, 'desc',len(d['Description']),'short',len(d['ShortDescription']),'feat max',max(map(len,d['Features'])),'terms words',words)
assert not errs, errs

with open(f'{ROOT}/listing.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f, quoting=csv.QUOTE_MINIMAL, lineterminator='\r\n')
    w.writerow(['Field','ID','Type (Type)','default']+LOC)
    for field,i,t in rows:
        w.writerow([field,i,t,default(field)]+[val(field,l) for l in LOC])
print(len(rows),'rows')
