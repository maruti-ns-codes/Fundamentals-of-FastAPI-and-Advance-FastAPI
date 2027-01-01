#HTTP request structure

HTTP Method    ----	  GET	Defines                     ----  requested action
URL	           ----   /students/1	                    ----  Identifies resource
HTTP Version   ----  	HTTP/1.1	                      ----  Specifies protocol version
Host	         ----   Host: localhost:8000	          ----  Identifies server
Accept         ---- 	Accept: application/json        ----  Specifies accepted response format
Content-Type   ----  	Content-Type: application/json  ----	 Specifies request body format
Authorization  ----  	Authorization: Bearer token	    ----  Sends authentication credentials
User-Agent     ----	  User-Agent: Python-Requests	    ----  Identifies client
Request Body	 ----   "{""name"":""Asha""}"	          ----   Sends data to server

#Example
POST /students HTTP/1.1
Host: localhost:8000
Content-Type: application/json
Accept: application/json

{
    "name": "Asha",
    "age": 25
}

#HTTP response structure

HTTP Version     ----  	HTTP/1.1                    ----	Protocol version
Status Code      ----  	200	                        ----  Indicates request result
Reason Phrase    ----  	OK	                        ----  Describes status
Content-Type     ----  	application/json            ----	Response data format
Content-Length   ----  	45      	                  ----  Response body size in bytes
Set-Cookie       ----  	session=123	                ----  Sends cookie to client
Response Body    ----  	"{""message"":""Success""}"	----  Returns requested data

#Example
HTTP/1.1 200 OK
Content-Type: application/json

{
    "message": "Student retrieved successfully"
}

#HTTP status codes

#2xx – Success
200  ----	OK
201  ----	Created
202  ----	Accepted
204  ----	No Content

#3xx – Redirection
301   ---- 	Moved Permanently
302   ----	Found
304   ----	Not Modified
307   ----	Temporary Redirect
308   ----	Permanent Redirect

#4xx – Client Errors
400    ----  	Bad Request
401    ----  	Unauthorized
403    ----  	Forbidden
404    ----  	Not Found
405    ----  	Method Not Allowed
409    ----  	Conflict
415    ----  	Unsupported Media Type
422    ----  	Unprocessable Content
429    ----  	Too Many Requests

#5xx – Server Errors
Code	Meaning
500    ----  	Internal Server Error
501    ----  	Not Implemented
502	   ----   Bad Gateway
503    ----  	Service Unavailable
504    ----  	Gateway Timeout










