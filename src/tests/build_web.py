import re,sys
s=open('/home/claude/stuiver/src/stuiver.html').read()
yml=open('/home/claude/stuiver/src/apk/apktool.yml').read()
vn=re.search(r"versionName: '([^']+)'",yml).group(1)
s=s.replace('__APP_VN__',vn)
lib=open('/home/claude/build/supabase.js').read();xl=open('/home/claude/build/xlsx.js').read()
i=s.index('<script>\n/* ---------- helpers');s2=s[:i]+'<script>'+lib+'</script>\n<script>'+xl+'</script>\n'+s[i:]
s2=s2.replace('<meta charset="utf-8">','<meta charset="utf-8">\n'+open('/home/claude/build/csp.txt').read(),1)
open('/home/claude/build/Stuiver.html','w').write(s2)
print('built',vn,len(s2))
