import re
p="android/app/src/main/AndroidManifest.xml"
s=open(p).read()
if 'android:scheme="foldtunes"' not in s:
    f='''
            <intent-filter>
                <action android:name="android.intent.action.VIEW" />
                <category android:name="android.intent.category.DEFAULT" />
                <category android:name="android.intent.category.BROWSABLE" />
                <data android:scheme="foldtunes" android:host="callback" />
            </intent-filter>
        '''
    s=s.replace("</activity>",f+"</activity>",1)
    open(p,"w").write(s)
print("manifest patched")
