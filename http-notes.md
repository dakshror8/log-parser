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
application/octet-stream means "just bytes, type unknown". This server guesses the type from the file extension and doesn't recognise ".log", so it falls back to that. It says nothing about encoding support. 
"application/json" tells the client to parse the body as JSON. It's mainly for programs to read, and charset=utf-8 states the text encoding.

1. Difference between 4xx and 5xx status codes:
4xx status codes include client-side errors(request sent by browser or app is invalid) whereas 5xx status code include server-side errors(the request was valid but the server failed to fulfill it). Root cause: For 4xx, invalid syntax, missing authentication, forbidden access, incomplete request, too many requests. For 5xx, server crash, database failure, timeout, misconfigured backend infrastructure.

2. Your API receives {"age": "abc"} where a number is expected.
Your API's database is down. Which class now?
422 (Unprocessable Entity), where the request syntax is correct but the data fail to satisfy business rules or validation like age must be a number.
It's also what FastAPI returns by default for this kind of validation error. A small wording point: "age must be a number" is input validation (checking type and shape), not a business rule. A business rule would be something like "you must be 18 to book".

3. Which class should it return, and why?
Code	Name	When
500	Internal Server Error	Something failed unexpectedly, such as an unhandled exception
501	Not Implemented	The server doesn't support that method, as with your POST
503	Service Unavailable	The server can't handle requests right now

For a database outage, 503 is the most informative choice, because it tells the client the problem may be temporary. An unhandled database exception would typically surface as 500.