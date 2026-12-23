# عداد الكلمات — محلل النصوص

محلل نصوص عربي فوري يحسب الكلمات والأحرف والجمل والفقرات ووقت القراءة وأكثر الكلمات تكرارًا.

## Features

- تحليل فوري أثناء الكتابة
- الكلمات والأحرف مع وبدون مسافات
- الجمل والفقرات ووقت القراءة التقديري
- أكثر الكلمات تكرارًا
- يعمل محليًا دون إرسال النص

## Run locally

No build step or dependencies are required. Open `index.html` in a browser. الصق النص أو اكتبه لتحصل على التحليل فورًا.

Or serve this folder:

```bash
python3 -m http.server 8000
```

## Tech

- HTML
- CSS
- Vanilla JavaScript

## Privacy

Static and client-side: no account is required and entered data is not sent to a server. Any saved state stays in the browser's local storage.
