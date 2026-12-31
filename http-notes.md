```bash
curl -v http://127.0.0.1:8000/sample.log
```
Output- "GET /sample.log HTTP/1.1" 200 -

"-v" flag outputs all the steps involved in the connection. 
Client: GET Request for "sample.log"
Server: Response Header, Body- Received the contents of "sample.log".

```bash
curl -i http://127.0.0.1:8000/missing.txt
```
Client: GET request- for "missing.txt" resource on the server.

Server: code 404, message File not found

On client terminal- header and html content for error.

"-i" flag return header and content of response

```bash
curl -I http://127.0.0.1:8000/sample.log
```

Client: HEAD request to GET sample.log
Server: Headers a GET would return, without the body.

Response: 
HTTP/1.0 200 OK
Server: SimpleHTTP Python/3.15.2
Date: Thu, 31 Dec 2026 07:07:14 GMT
Content-type: application/octet-stream
Content-Length: 138
Last-Modified: Wed, 30 Dec 2026 06:42:46 GMT

"-I" flag return header for the response

```bash
curl -i -X POST http://127.0.0.1:8000/sample.log
```

Client: POST request without body.
Server: code 501 -> unsupported method('POST').
On client terminal: Header for 501 response and html content for the same.
"-i" flag will output header and content of response. 
Why? because server doesn't know how to process POST method.

```bash
curl -i https://api.github.com/repos/dakshror8/log-parser
```

Client: GET request to "https://api.github.com/repos/dakshror8/log-parser"
Server: Code-200, Protocol- HTTP/1.1 and Content(json)- Header, Body of response


"-v" vs "-i" vs "-I"?
"-v" flag shows all the steps that take place betwenn client and server.
"-i" flag sends http request nd prints the response.
"-I" flag asks for the headers a GET request would return. 

Content-type difference-
"application/octet-stream" represents raw bytes without any encoding support. It is returned by a minimal/simple server such as out python http server. "application/json" represents JSON-type content with UTF-8 encoding support. It's easy to read for user facing websites.