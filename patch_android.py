
from pathlib import Path
import re

manifest = Path(
    "android/app/src/main/AndroidManifest.xml"
)

if not manifest.exists():
    raise SystemExit("ERROR: AndroidManifest.xml not found")

content = manifest.read_text()

if 'android:scheme="foldtunes"' in content:
    print("FoldTunes deep link already registered")
else:
    pattern = (
        r'(<activity\b'
        r'(?=[^>]*android:name="[^"]*MainActivity")'
        r'[^>]*>.*?</activity>)'
    )

    match = re.search(pattern, content, re.DOTALL)

    if not match:
        raise SystemExit(
            "ERROR: MainActivity not found in AndroidManifest.xml"
        )

    activity = match.group(1)

    intent_filter = """
            <intent-filter>
                <action android:name="android.intent.action.VIEW" />
                <category android:name="android.intent.category.DEFAULT" />
                <category android:name="android.intent.category.BROWSABLE" />
                <data android:scheme="foldtunes"
                      android:host="callback" />
            </intent-filter>
"""

    updated_activity = activity.replace(
        "</activity>",
        intent_filter + "</activity>",
        1
    )

    content = content.replace(activity, updated_activity, 1)
    manifest.write_text(content)

    print("FoldTunes deep link registered successfully")
