#!/usr/bin/env python3
"""Eliran (Amir's brother-in-law) channel: same as main build, PIN 6114, updates from eliran/. usage: make_eliran.py SRC OUT"""
import sys
s=open(sys.argv[1]).read()
def rep(a,b,cnt=1):
    global s
    assert a in s,a[:70]
    s=s.replace(a,b) if cnt==0 else s.replace(a,b,cnt)
rep("ונועדה <b>לשימושו האישי ולשימוש אחיו – דודו, שלומי וסנדי – בלבד</b>","ונועדה <b>לשימושו האישי ולשימוש משפחתו – אחיו דודו, שלומי וסנדי וגיסו אלירן – בלבד</b>")
rep("H(code)===H('88'+'60')","H(code)===H('61'+'14')")
rep("api.github.com/repos/amirevgi32-cell/kalil-app/contents/version.json?ref=main","api.github.com/repos/amirevgi32-cell/kalil-app/contents/eliran/version.json?ref=main",0)
rep("kalil-app/main/version.json'","kalil-app/main/eliran/version.json'")
rep("kalil-app@main/version.json'","kalil-app@main/eliran/version.json'")
rep("KalilNative.installApk(UPD_BASE+'kalil.apk')","KalilNative.installApk(UPD_BASE+'eliran/kalil.apk')",0)
rep("UPD_BASE+'index.html'","UPD_BASE+'eliran/index.html'",0)
open(sys.argv[2],'w').write(s)
