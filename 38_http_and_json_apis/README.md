# HTTP and JSON APIs

Most of the work of connecting a customer's system to yours is one program
asking another for data over HTTP and getting JSON back. This chapter does it
with the standard library only, so you see every part before a package hides it.

Goals:
- turn Python data into JSON and back, including dates and bad input
- send GET and POST requests and read the status code, headers and body
- handle errors, retries and paging the way a real client has to

Read in order: `01_json.py`, `02_requests_and_status_codes.py`,
`03_retries_and_paging.py`.

Every request goes to a small server that the lesson starts on your own
machine (127.0.0.1), so nothing leaves your computer.

Feeds: FDE roadmap goal 1 (Python command line tool, FDE course chapter 1) and
the HTTP step that leads to the services in goals 9 to 12.

No installs needed.
