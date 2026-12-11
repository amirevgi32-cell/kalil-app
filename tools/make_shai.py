#!/usr/bin/env python3
"""Shai (Amir's good friend) permanent channel (own responsibility): main build, PIN 1990, updates from shai/, own-responsibility disclaimer. usage: make_shai.py SRC OUT"""
import sys
s=open(sys.argv[1]).read()
def rep(a,b,cnt=1):
    global s
    assert a in s,a[:70]
    s=s.replace(a,b) if cnt==0 else s.replace(a,b,cnt)
rep("<p>האפליקציה פותחה ע״י <b>עמיר איבגי</b> ונועדה <b>לשימושו האישי ולשימוש אחיו – דודו, שלומי וסנדי – בלבד</b>. אם היא הגיעה למישהו אחר, היא אינה מיועדת לשימושו, והמפתח אינו נושא באחריות לכל שימוש בה או לתוצאותיו.<br>המידע בה כללי, ואינו מחליף ייעוץ רפואי, תזונתי או אימוני מקצועי.</p>",
    "<p>האפליקציה פותחה ע״י <b>עמיר איבגי</b> לשימושו האישי, וניתנה לשי לשימושה האישי, <b>באחריותה בלבד</b>.<br><b>זו אינה אפליקציה רפואית.</b> המידע בה כללי, ואינו מחליף ייעוץ רפואי, תזונתי או אימוני מקצועי – לפני שינוי בתזונה, צום או פעילות גופנית יש להתייעץ עם רופא.<br>השימוש באפליקציה הוא באחריותה הבלעדית של המשתמשת, ו<b>עמיר איבגי אינו אחראי לשום דבר שחלילה יקרה</b> בעקבות השימוש בה או לתוצאותיו.</p>")
rep("H(code)===H('88'+'60')","H(code)===H('19'+'90')")
rep("api.github.com/repos/amirevgi32-cell/kalil-app/contents/version.json?ref=main","api.github.com/repos/amirevgi32-cell/kalil-app/contents/shai/version.json?ref=main",0)
rep("kalil-app/main/version.json'","kalil-app/main/shai/version.json'")
rep("kalil-app@main/version.json'","kalil-app@main/shai/version.json'")
rep("KalilNative.installApk(UPD_BASE+'kalil.apk')","KalilNative.installApk(UPD_BASE+'shai/kalil.apk')",0)
rep("UPD_BASE+'index.html'","UPD_BASE+'shai/index.html'",0)
TRIAL="\ntry{localStorage.removeItem('kl_trial0')}catch(e){}\n"
rep("\nrender();try{lockInit()}catch(e){}\n}\n</script>","\nrender();try{lockInit()}catch(e){}\n"+TRIAL+"}\n</script>")
open(sys.argv[2],'w').write(s)
