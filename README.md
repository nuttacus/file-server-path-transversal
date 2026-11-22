# File Server: Finding and Fixing a Path Traversal Bug

A small TCP file server, shown twice: first with a path traversal vulnerability, then fixed. All testing was done on my own machine against my own files.

> **Do not run `vulnerable/` on a public network.**

## Layout

```
file_server.py   the corrected server
file_client.py   a small demo client
shared/          the only folder the server is allowed to serve
```

## 1. The bug

The server reads a file name from the client and opens it directly, checking only that the file exists. Because the client controls the name, it can send `../` sequences or an absolute path and read files outside the folder that was meant to be shared. This class of bug is called path traversal.

## 2. The exploit (local only)

_Add the steps and a screenshot here: put a test file outside the served folder, request it with `../test.txt` from the client, and show that the vulnerable server returns it._

## 3. The fix

The fixed server only serves files from a `shared/` folder:

1. `os.path.realpath()` turns the requested path into a full path, resolving `..` and symbolic links.
2. `os.path.commonpath()` confirms the result is still inside `shared/`.
3. If not, the server replies with the same "file not found" message it uses for a missing file, so it does not reveal which paths exist.

I tested the fixed server with four requests:

| Request | Result |
| --- | --- |
| `secret_data.txt` (inside `shared/`) | File returned |
| `../outside.txt` | `Error:FILE_NOT_FOUND` |
| `/etc/hostname` (absolute path) | `Error:FILE_NOT_FOUND` |
| `missing.txt` | `Error:FILE_NOT_FOUND` |

## Run it

```
New-Item -ItemType Directory -Force shared
Set-Content -Path shared\secret_data.txt -Value "This is demo secret data."
python file_server.py        # terminal 1
python file_client.py        # terminal 2
```

## What is still weak

No authentication, no encryption and no limit on request size. This is a learning example, not a production server.

## What I learned

How a trusted-looking input becomes an attack path, and how to validate paths by resolving them first and checking where they land.

Built by Chloe.
