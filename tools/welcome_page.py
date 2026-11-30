"""One-off: draws the pinned welcome post (welcome/welcome.png + .jpg). Run from the repo root."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from style import *
H = PAGE_H
RED=(140,24,30); BLUE=(28,62,104); GREEN=(30,84,52); PURPLE=(88,56,96)
img = paper(H); d = ImageDraw.Draw(img)
# masthead (custom ears/dateline)
d.line([M,44,W-M,44], fill=INK, width=1)
ef=font(BASK_I,17); eb=font(OLD_B,15)
for x0,l1,l2 in [(M,"THE DAILY","History Edition"),(W-M-150,"FIVE A DAY","Every day · Free")]:
    d.rectangle([x0,58,x0+150,134], outline=INK, width=1)
    spaced(d,x0+75,72,l1,eb,INK,2,"c"); centred(d,98,l2,ef,GREY,cx=x0+75)
centred(d,44,"On This Day",font(P_BLACK,80),INK)
d.line([M,156,W-M,156],fill=INK,width=4); d.line([M,163,W-M,163],fill=INK,width=1)
df=font(OLD_B,16)
spaced(d,M,172,"BRITAIN & AMERICA",df,INK,1.5)
spaced(d,W/2,172,"WELCOME",df,INK,3,"c")
spaced(d,W-M,172,"ESTABLISHED 2026",df,INK,1.5,"r")
d.line([M,198,W-M,198],fill=INK,width=1)
# band
d.rectangle([M,212,W-M,396], fill=INK)
kicker(d,226,"PLEASE COME IN",PAPER)
centred(d,246,"Welcome!",font(P_BLACK,104),PAPER)
centred(d,406,"Your daily edition of history – five stories every day",font(P_ITAL,30),GREY)
d.line([M,456,W-M,456],fill=INK,width=2)
centred(d,476,"EVERY DAY ON THIS PAGE",font(OLD_B,22),INK) if False else spaced(d,W/2,478,"EVERY DAY ON THIS PAGE",font(OLD_B,20),INK,4,"c")
rows=[(RED,"1","Born on this day","Famous birthdays from both sides of the Atlantic"),
      (INK,"2","We remember","The much-loved names we lost on this date"),
      (RED,"3","On this day in history","Great moments, from coronations to moon landings"),
      (BLUE,"4","Top of the charts","Who was Number 1 in Britain and America"),
      (GREEN,"5","Sport on this day","Great matches, records and champions")]
y=528; rh=118
for i,(col,n,t,s) in enumerate(rows):
    cy=y+i*rh
    d.ellipse([M,cy+8,M+64,cy+72],fill=col)
    f=font(OLD_B,38); bb=d.textbbox((0,0),n,font=f); d.text((M+32-(bb[0]+bb[2])/2, cy+40-(bb[1]+bb[3])/2),n,font=f,fill=PAPER)
    d.text((M+92,cy),t,font=font(P_BOLD,46),fill=INK)
    d.text((M+92,cy+58),s,font=font(BASK,30),fill=GREY)
    if i<4: d.line([M+92,cy+rh-10,W-M,cy+rh-10],fill=HAIR,width=1)
# call to action box
by=y+5*rh+8
d.rectangle([M,by,W-M,by+132],outline=INK,width=3)
d.rectangle([M+7,by+7,W-M-7,by+125],outline=INK,width=1)
centred(d,by+18,"Follow the Page so you never miss an edition",font(P_BOLD,38),INK)
centred(d,by+72,"and tell us your memories in the comments",font(BASK_I,32),RED)
d.line([M,H-70,W-M,H-70],fill=INK,width=1); d.line([M,H-66,W-M,H-66],fill=INK,width=1)
centred(d,H-56,"Britain & America  ·  Every day  ·  Free",font(BASK_I,20),GREY)
img.save("welcome/welcome.png"); img.convert("RGB").save("welcome/welcome.jpg",quality=92)
print(by+132, H-70)
