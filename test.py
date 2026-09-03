import urllib.request
import urllib.parse
boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'
body = (f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="file"; filename="test.png"\r\n'
        f'Content-Type: image/png\r\n\r\n').encode('utf-8') + open('test.png', 'rb').read() + (f'\r\n--{boundary}--\r\n').encode('utf-8')
req = urllib.request.Request('http://localhost:5000/upload_v3', data=body, headers={'Content-Type': f'multipart/form-data; boundary={boundary}'})
print(urllib.request.urlopen(req).read().decode('utf-8'))