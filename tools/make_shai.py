#!/usr/bin/env python3
"""Shai (Amir's good friend) 2-day trial channel: main build, PIN 1990, updates from shai/, trial disclaimer + 48h expiry. usage: make_shai.py SRC OUT"""
import sys
s=open(sys.argv[1]).read()
def rep(a,b,cnt=1):
    global s
    assert a in s,a[:70]
    s=s.replace(a,b) if cnt==0 else s.replace(a,b,cnt)
rep("<p>האפליקציה פותחה ע״י <b>עמיר איבגי</b> ונועדה <b>לשימושו האישי ולשימוש אחיו – דודו, שלומי וסנדי – בלבד</b>. אם היא הגיעה למישהו אחר, היא אינה מיועדת לשימושו, והמפתח אינו נושא באחריות לכל שימוש בה או לתוצאותיו.<br>המידע בה כללי, ואינו מחליף ייעוץ רפואי, תזונתי או אימוני מקצועי.</p>",
    "<p>האפליקציה פותחה ע״י <b>עמיר איבגי</b> לשימושו האישי, וניתנה לשי <b>לניסיון בלבד, ליומיים</b>.<br><b>זו אינה אפליקציה רפואית.</b> המידע בה כללי, ואינו מחליף ייעוץ רפואי, תזונתי או אימוני מקצועי – לפני שינוי בתזונה, צום או פעילות גופנית יש להתייעץ עם רופא.<br>השימוש באפליקציה הוא באחריות המשתמש בלבד, ו<b>עמיר איבגי אינו אחראי לשום דבר שחלילה יקרה</b> בעקבות השימוש בה או לתוצאותיו.</p>")
rep("H(code)===H('88'+'60')","H(code)===H('19'+'90')")
rep("api.github.com/repos/amirevgi32-cell/kalil-app/contents/version.json?ref=main","api.github.com/repos/amirevgi32-cell/kalil-app/contents/shai/version.json?ref=main",0)
rep("kalil-app/main/version.json'","kalil-app/main/shai/version.json'")
rep("kalil-app@main/version.json'","kalil-app@main/shai/version.json'")
rep("KalilNative.installApk(UPD_BASE+'kalil.apk')","KalilNative.installApk(UPD_BASE+'shai/kalil.apk')",0)
rep("UPD_BASE+'index.html'","UPD_BASE+'shai/index.html'",0)
TRIAL=r"""
/* ===== ניסיון ליומיים (שי) ===== */
const TRIAL_H=48;
function trialT0(){let t=+(localStorage.getItem('kl_trial0')||0);if(!t){t=Date.now();try{localStorage.setItem('kl_trial0',t)}catch(e){}}return t}
function trialLeft(){return trialT0()+TRIAL_H*3600000-Date.now()}
function trialCheck(){const l=trialLeft();if(l>0)return;if(document.getElementById('trialEnd'))return;const o=document.createElement('div');o.id='trialEnd';o.setAttribute('data-nosk','');o.style.cssText='position:fixed;inset:0;z-index:100000;display:flex;align-items:center;justify-content:center;background:linear-gradient(160deg,#ecfdf3,#d9f99d);color:#14532d;text-align:center;padding:24px';
 o.innerHTML=`<div style="max-width:340px"><div style="font-size:64px">🥑</div><h2 style="margin:8px 0">תקופת הניסיון הסתיימה</h2><p style="line-height:1.6">היומיים של הניסיון בקליל נגמרו. תודה שניסית! 💚<br>אם תרצי להמשיך – דברי עם עמיר.</p><button id="trialUpd" style="margin-top:14px;padding:12px 18px;border:0;border-radius:14px;background:#16a34a;color:#fff;font:inherit;font-weight:700">בדיקת עדכון</button><p class="small" style="opacity:.7;margin-top:14px">האפליקציה אינה רפואית וניתנה לניסיון בלבד.</p></div>`;
 document.body.appendChild(o);document.getElementById('trialUpd').onclick=()=>{try{updCheck(false);setTimeout(()=>{try{if(UPD.info&&(UPD.info.apk>appVer().apk||UPD.info.html>Math.min(appVer().html,APPV)))act.updNow()}catch(e){}},4000)}catch(e){}}}
setInterval(trialCheck,60000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)trialCheck()});
setTimeout(()=>{trialCheck();const l=trialLeft();if(l>0&&!document.getElementById('splash')){const h=Math.ceil(l/3600000);try{toast(`🕑 ניסיון: נותרו ${h>24?Math.ceil(h/24)+' ימים':h+' שעות'}`)}catch(e){}}},2500);
"""
rep("\nrender();try{lockInit()}catch(e){}\n}\n</script>","\nrender();try{lockInit()}catch(e){}\n"+TRIAL+"}\n</script>")
open(sys.argv[2],'w').write(s)
