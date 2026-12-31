## Goal: Processes and ports investigation
## What I did - 
```bash
python3 -m http.server 8000 --bind 127.0.0.1
```
Ran above command on two separate Ubuntu terminals.
## What it does - 
It starts http server as python process through http.server module
## Error 
I saw "Address already in use" when tried to run the command with same port
## How I found the process - 
```bash
ss -ltnp
```
Ran above command to investigate listening TCP-sockets with process ID

## What I found
Output:
State     Recv-Q    Send-Q         Local Address:Port         Peer Address:Port    Process
LISTEN    0         1000          10.255.255.254:53                0.0.0.0:*
LISTEN    0         511                127.0.0.1:6379              0.0.0.0:*
LISTEN    0         5                  127.0.0.1:8001              0.0.0.0:*        users:(("python3",pid=468,fd=3))
LISTEN    0         5                  127.0.0.1:8000              0.0.0.0:*        users:(("python3",pid=465,fd=3))
## How I fixed it
```bash
kill <pid>
```
Ran above command to kill the process with process ID- pid
## What -l -t -n -p mean (check `man ss`)
ss is a command-line tool used to get sockets info.
syntax - ss [Options] [Filter]
-l option filter listening sockets only, which are hidden by default.
-t : filter TCP sockets
-n : It means "numeric": show port numbers as they are instead of translating them into service names.
-p : display process info running the socket
## 500 / 501 / 503 in my own words
500- Internal Server Error, occur when server encounters an unexpected error.
501- The server can't support that kind of request, such as an unknown method.
503- the server temporarily can't serve you, for example, because it's overloaded or under maintenance.