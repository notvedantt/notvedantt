"""Render Vedant's standalone studio loop. Requires Python 3.10+ and Pillow."""
from PIL import Image, ImageDraw
from pathlib import Path
from math import sin, cos, pi
import random
ROOT=Path(__file__).resolve().parents[1]
emblem=Image.open(ROOT/'scripts'/'hot-wheels.webp').convert('RGBA').resize((180,57),Image.Resampling.LANCZOS)
# Seven rows, most significant pixel first.
letters=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',[
'0e11111f111111','1e11111e11111e','0f10101010100f','1e11111111111e','1f10101e10101f','1f10101e101010','0f10101311110e','1111111f111111','0e04040404040e','0702020212120c','11121418141211','1010101010101f','111b1515111111','11191513111111','0e11111111110e','1e11111e101010','0e11111115120d','1e11111e141211','0f10100e01011e','1f040404040404','1111111111110e','11111111110a04','1111111515150a','11110a040a1111','11110a04040404','1f01020408101f',
'0e11131519110e','040c040404040e','0e11010204081f','1e01010e01011e','02060a121f0202','1f10101e01011e','0e10101e11110e','1f010204080808','0e11110e11110e','0e11110f01010e']))
letters.update({'>':'10080402040810','/':'01010204081010','.':'00000000000606',':':'00060600060600','-':'0000001f000000','_':'0000000000001f','$':'040f140e051e04','+':'0004041f040400','~':'00000815120000','#':'0a0a1f0a1f0a0a',' ':'00000000000000'})
def R(x,y,w,h,c): d.rectangle((x,y,x+w-1,y+h-1),'#'+c)
def L(p,c,w=1): d.line(p,'#'+c,w)
def P(p,c): d.polygon(p,'#'+c)
def O(x,y,w,h,c): d.ellipse((x,y,x+w-1,y+h-1),'#'+c)
def T(x,y,s,c,k=1):
    for a in s:
        for i,row in enumerate(bytes.fromhex(letters[a])):
            for j in range(5):
                if row & (16>>j): R(x+k*j,y+k*i,k,k,c)
        x+=6*k
def glow(x,y,rad,c,alpha):
    mask=Image.new('L',im.size)
    g=ImageDraw.Draw(mask)
    for i in range(rad,0,-2):g.ellipse((x-i,y-i,x+i,y+i),int(alpha*(1-i/rad)**2))
    im.paste('#'+c,(0,0,440,224),mask)
ink='101122'; wood='864747'; gold='ffbd72'; cream='ffecc2'; red='ff4439'
def frame(f):
    global im,d
    t=2*pi*f/84
    rng=random.Random(10)
    im=Image.new('RGB',(440,224),'#1b1d36')
    d=ImageDraw.Draw(im)
    for x in range(0,440,24):
        R(x,0,12,181,'1f213c'); R(x,0,1,181,'22243f')
    glow(59,93,145,'ac6bec',110);glow(137,111,83,'ff8c47',100)
    glow(226,107,107,'4278ef',98);glow(383,47,69,'ef425c',49)
    R(0,176,440,6,'422938');R(0,176,440,1,'805055')
    for j,c in enumerate(['5b3540','533141','482d3c','402a3b']):
        y=182+j*12;R(0,y,440,11,c);R(0,y,440,1,'764049' if j<2 else '553044')
        for x in range((j*39)%94,440,94):R(x,y,2,11,'342333')
        for i in range(25): R(rng.randrange(440),y+rng.randrange(2,10),rng.randrange(3,20),1,'472b3a')
    O(17,180,87,7,'352135');O(124,180,196,7,'362238')
    # Dusk through the sash window
    R(13,19,107,99,ink);R(14,19,105,1,'575476')
    for y,c in enumerate(['5053aa','605cb9','7768cb','8d70d2','a977d2','c37cca','e084b8','f48f9f','ffa080','ffb37a','ffc783','ffda91']):
        R(17,23+y*8,99,8,c)
    for x,y in [(24,30),(39,48),(58,34),(98,32),(79,42),(107,53)]:
        R(x,y,1,1,cream)
        if sin(t*2+x)>.64: R(x-1,y,3,1,cream);R(x,y-1,1,3,cream)
    O(79,52,27,27,'fff1b2')
    for y in [69,73,76]: R(78,y,30,1,'ffaca0')
    for x,y,w in [(29,41,23),(73,34,15),(62,58,28),(20,70,26),(86,79,21),(30,78,24)]:
        x+=round(5*sin(t+y/9))
        c='eba1ce' if y<50 else 'ffb1b4'
        R(x,y,w,2,c);R(x+w//3,y-3,w//2,3,c);R(x+4,y-1,w//2,2,c);R(x+3,y+2,w,1,'c685c9')
    for j,c in enumerate(['946290','614d83','383762']):
        x=17
        while x<116:
            w=min(rng.randint(6,14),116-x);y=rng.randint(76,90)+j*8
            R(x,y,w,114-y,c)
            if w>5:R(x+3,y-3,2,3,c)
            for a in range(x+2,x+w-1,4):
                for b in range(y+3,112,5):
                    if rng.random()<.42:R(a,b,2,2,rng.choice(['ffca85','ed908c','a78ae1']))
            x+=w
    R(17,113,99,5,ink);R(17,64,99,4,ink);R(64,23,4,92,ink);R(68,23,1,90,'684471');R(17,68,99,1,'734776')
    R(9,117,115,6,'532f3d');R(9,116,115,3,'b56a58');R(9,116,115,1,'ffb571')
    # Nameplate and clock
    R(168,19,101,29,ink);R(170,21,97,24,'9f604d');R(171,22,95,21,cream)
    T(184,26,'VEDANT','372437',2)
    for x in [175,260]:R(x,31,2,2,'b46a4e')
    O(279,20,31,31,ink);O(281,22,27,27,'b97a66');O(282,23,25,25,cream)
    for a in range(12):R(round(294+10*sin(a*pi/6)),round(35-10*cos(a*pi/6)),1,1,'905653')
    L([(288,31),(294,35),(301,30)],ink,2)
    a=(f//7)*pi/6;L([(294,35),(round(294+9*sin(a)),round(35-9*cos(a)))],'dc5945')
    # Two pixel racing emblems
    for x,w in [(321,40),(365,66)]:
        R(x,19,w,30,ink);R(x+1,20,w-2,27,'76506a');R(x+2,21,w-4,25,'17182d')
    P([(324,40),(333,29),(336,28),(350,28),(347,31),(336,31),(334,32),(328,40)],red)
    P([(330,40),(336,33),(346,33),(343,36),(337,36),(334,40)],red)
    P([(341,40),(352,28),(358,28),(347,40)],red)
    # Floating shelves
    for y in (88,130):
        R(328,y+4,96,3,'15162b');R(326,y,98,5,'633747');R(326,y,98,3,'ae5f4b');R(326,y,98,1,'ea9660')
        for x in (333,413):R(x,y+5,4,5,'211928')
    for x,h,w,c in [(332,17,9,'478bc0'),(342,21,5,'fa6155'),(348,15,7,'e99354'),(356,23,6,'8a6bde'),(363,19,5,'56c8ae')]:
        R(x,88-h,w,h,c);R(x,91-h,w,2,'402e4e');R(x,84,w,1,cream)
    R(389,79,15,9,'c27254');R(387,78,19,3,'ffb776')
    for x,y in [(396,62),(390,68),(402,67)]:
        R(x-2,y,5,78-y,'358375');R(x-1,y-1,2,76-y,'79d997')
    # Miniature single seater
    R(341,112,10,4,red);R(344,116,5,8,'b8353b')
    P([(343,123),(353,117),(361,117),(365,112),(370,112),(372,118),(384,120),(408,126),(408,128),(344,128)],red)
    R(355,120,21,2,'ff8b62');R(371,118,8,2,ink);R(374,115,4,3,'ffcd51')
    R(365,124,42,2,cream);R(399,126,13,3,red)
    for x in (354,392):
        O(x-6,117,13,13,'0a0c19');O(x-4,119,9,9,'a04543');O(x-3,120,7,7,'18162a');R(x-1,122,3,3,'aaa6b7')
    # Large plant
    R(56,131,3,34,'357265')
    for x,y,s in [(57,130,1),(56,136,-1),(59,141,1),(57,148,-1),(58,154,1)]:
        P([(x,y+5),(x+s*5,y-2),(x+s*14,y-3),(x+s*21,y+2),(x+s*16,y+5),(x+s*8,y+5),(x,y+8)],'318579')
        L([(x,y+4),(x+s*6,y-2),(x+s*14,y-2),(x+s*19,y+1)],'72cc80',2)
    R(45,162,26,21,'a84e43');R(45,162,7,20,'e57c51');R(42,159,32,6,'c9654a');R(42,159,32,2,'ffaf68');R(45,165,26,2,'803e3d')
    # Desk and lamp
    for x in (137,303):
        R(x,141,8,42,'4a2c35');R(x,144,2,38,'a75647')
    R(126,136,196,9,'643041');R(126,136,196,5,'ae5e4d');R(126,136,196,2,'ffbc6d')
    R(142,84,4,52,'695066');R(143,84,1,50,'e6a766');R(134,133,20,3,'d6844f')
    P([(135,67),(152,67),(159,85),(128,85)],'ffb03d');R(128,84,32,3,'ffeb98')
    P([(134,70),(140,70),(136,83),(130,83)],'ffce56')
    for y in range(87,136):
        w=16+(y-87)//3
        band=im.crop((144-w,y,144+w,y+1))
        im.paste(Image.blend(band,Image.new('RGB',band.size,'#ffc466'),.25-(y-87)*.0035),(144-w,y))
    glow(144,85,47,'ffbf54',98)
    # Monitor
    R(208,120,22,14,'454057');R(200,132,38,4,'635973')
    R(158,55,123,74,ink);R(159,55,121,72,'4c4e6a');R(159,55,121,1,'88879e');R(162,59,115,64,'0a1327')
    R(162,59,115,9,'222d48')
    for i,c in enumerate([red,'ffcc6c','54dd93']):R(165+5*i,62,3,3,c)
    R(272,124,3,1,'6df9ad')
    lines=[('> GIT STATUS','a1b9ff'),('ON BRANCH MAIN','65f9b7'),('TREE CLEAN','65f9b7'),('> CD AMLIS','a1b9ff'),('> PYTHON -V','a1b9ff'),('PYTHON 3.11','65f9b7'),('> GIT LOG -1','a1b9ff'),('UPDATE README','65f9b7')]
    n=f*len(lines)//84
    for i in range(5):
        s,c=lines[(n+i-4)%len(lines)]
        if i==4:
            s=s[:int((f*len(lines)%84)/5)+1]
            if f%8<5:R(166+len(s)*6,111,4,7,'ffe699')
        T(166,71+i*10,s,c)
    R(178,133,52,3,'282239')
    for x in range(180,229,4):R(x,132,3,2,'8892bd')
    # Mug
    R(297,124,9,9,cream);R(298,126,6,5,'38253a');R(284,121,16,15,'f1b885');R(284,121,12,14,cream);R(286,121,12,2,'66343c')
    R(288,126,5,3,red);R(289,129,3,1,red)
    for j in range(3):
        h=(f+j*9)%28
        if h<21:
            x=291+round(3*sin(h*.4+j*2))
            L([(x,119-h),(x,117-h),(x+1,116-h),(x+1,115-h)],['ecd3ca','a49aaf','625b78'][h//7],2)
    # Chair
    O(201,182,67,5,'2c1b31');R(230,154,6,24,'26223a');R(212,177,44,4,'19172b')
    for x in (212,232,252):O(x,179,6,6,ink)
    R(206,149,56,8,ink);R(207,149,54,3,'545375');R(248,127,11,27,'19192e')
    R(243,121,24,28,'24253e');R(244,120,21,3,'5d5879');R(243,122,3,26,'484764');R(247,125,17,21,'353653');R(250,130,11,2,'534767')
    # Ginger cat
    O(339,180,76,7,'352033')
    lift=round((1+cos(t*2))*.7)
    a=round(4*sin(t*2))
    L([(366,180),(346,180),(339,178+a//2),(335,174+a)],'df773e',4)
    R(333,172+a,5,4,'ffcf87')
    O(353,165-lift,43,19+lift,'f39243');R(357,174,40,9,'f39243')
    for x in (363,370,377): R(x,166-lift,3,5,'ca603e')
    R(382,164,21,16,'ffab50');P([(382,165),(382,158),(389,164),(396,164),(402,158),(402,166)],'ffab50')
    R(384,162,2,3,'c96149');R(399,162,2,3,'c96149')
    R(385,171,5,1,ink);R(396,171,5,1,ink);R(389,174,8,5,cream);R(392,173,2,2,'8f4039')
    for x in (379,393):R(x,179,11,4,'ffdc98')
    for j in range(2):
        h=(f+j*17)%42
        if h<29:T(404+h//5,155-h//2,'Z',['ffe7c7','afaccb','716888'][h//11])
    im=im.resize((1320,672),Image.Resampling.NEAREST)
    im.paste(emblem,(1104,74),emblem)
    return im
if __name__=='__main__':
    frames=[frame((i+9)%84) for i in range(84)]
    palette=frames[0].quantize(colors=244)
    out=[a.quantize(palette=palette,dither=Image.Dither.NONE) for a in frames]
    out[0].save(ROOT/'assets'/'garage.gif',save_all=True,append_images=out[1:],duration=100,loop=0,disposal=1,optimize=True)
