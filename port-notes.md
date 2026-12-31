## Goal: Processes and ports investigation
## What I did - 
```bash
python3 -m http.server 8000 --bind 127.0.0.1
```
Ran above command on two separate Ubuntu terminals.
## What it does - It starts http server from python
## Error I saw "Address already in use" when tried to run the command with same port
## How I found the process - 
```bash
ss -ltnp
```
Ran above command to investigate listening TCP-sockets with process ID
## How I fixed it
```bash
kill <pid>
```
Ran above command to kill the process with process ID- pid
## What -l -t -n -p mean (check `man ss`)
ss is a linux module used to get sockets info.
syntax - ss [Options] [Filter]
-l option filter listening sockets only, which are hidden by default.
-t : filter TCP sockets
-n : show numeric exact bandwidth without human-readable encoding
-p : display process info running the socket
## 500 / 501 / 503 in my own words
500- Internal Server Error, occur when server encounters an unexpected error.
501- The server can't support that kind of request, such as an unknown method.
503- the server temporarily can't serve you, for example, because it's overloaded or under maintenance.