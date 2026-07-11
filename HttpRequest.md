# HTTP Request/Response Cycle Report

**Student Name:** Sanchit Kumar  
**Course:** Web Technologies / Computer Networks  
**Website Analyzed:** https://www.python.org/  
**Browser:** Google Chrome (Developer Tools – Network Tab)

---

## HTTP Request Information

| Field | Value |
|-------|-------|
| **HTTP Method** | GET |
| **Full URL** | https://www.python.org/ |
| **Protocol** | HTTPS |
| **Status Code** | 200 OK |

The browser sends an HTTP **GET** request to retrieve the homepage of the Python website. The server responds with **200 OK**, indicating that the request was processed successfully and the webpage was returned.

---

## Request Headers

The browser sends several request headers to the server.

### 1. Host

```text
Host: www.python.org
```

Specifies the domain name of the server being requested.

### 2. User-Agent

```text
User-Agent: Mozilla/5.0 (Chrome)
```

Identifies the browser and operating system to the web server.

### 3. Accept

```text
Accept: text/html
```

Tells the server that the browser expects an HTML document.

### 4. Accept-Language

```text
Accept-Language: en-US,en;q=0.9
```

Indicates the preferred language for the returned webpage.

---

## Response Headers

The server returns several response headers.

### 1. Content-Type

```text
Content-Type: text/html
```

Indicates that the server is returning an HTML webpage.

### 2. Server

```text
Server: nginx
```

Identifies the web server software hosting the website.

### 3. Cache-Control

```text
Cache-Control: max-age=...
```

Specifies how the browser should cache the webpage.

### 4. Content-Encoding

```text
Content-Encoding: gzip
```

Indicates that the webpage has been compressed before being sent, reducing download time.

---

## Timing Breakdown

The Timing tab in Chrome DevTools provided the following measurements for the main document request.

| Timing Stage | Time |
|--------------|------:|
| Queueing | 1.74 ms |
| Stalled | 2.50 ms |
| Request Sent | 0.22 ms |
| Waiting for Server Response (TTFB) | 12.38 ms |
| Content Download | 15.91 ms |
| **Total Request Time** | **32.74 ms** |

> **Note:** DNS Lookup, TCP Connection, and TLS Handshake are not displayed because the browser reused an existing secure connection (connection reuse/keep-alive). This is normal behavior in modern browsers.

---

## Explanation of the Timing Stages

### Queueing

The request waits briefly before it is sent because the browser is managing multiple network requests simultaneously.

### Stalled

The browser pauses momentarily while preparing to send the request.

### Request Sent

The browser transmits the HTTP GET request to the web server.

### Waiting for Server Response (Time to First Byte - TTFB)

This is the time taken for the server to process the request and begin sending data back. In this request, the TTFB was **12.38 ms**, indicating a fast server response.

### Content Download

After receiving the first byte, the browser downloads the remaining webpage data. The download took **15.91 ms**.

---

## How DNS, TCP/IP, and HTTP/HTTPS Work Together

When a user enters **https://www.python.org** into the browser, the following steps occur:

1. **DNS Resolution**
   - The browser contacts a DNS server to convert **www.python.org** into an IP address.

2. **TCP Connection**
   - A reliable TCP connection is established between the browser and the web server.

3. **TLS Handshake**
   - Since the website uses HTTPS, the browser and server perform a TLS handshake to authenticate the server and establish an encrypted connection.

4. **HTTP Request**
   - The browser sends an HTTP **GET** request over the encrypted HTTPS connection.

5. **HTTP Response**
   - The server processes the request and returns the webpage along with response headers and a status code.

6. **Rendering**
   - The browser downloads additional resources such as CSS, JavaScript, fonts, and images before displaying the webpage.

---

## Difference Between HTTP and HTTPS

| HTTP | HTTPS |
|------|-------|
| Data is sent in plain text. | Data is encrypted using TLS/SSL. |
| Uses Port 80. | Uses Port 443. |
| No encryption. | End-to-end encrypted communication. |
| Less secure. | Protects user data from interception and tampering. |
| No certificate required. | Uses SSL/TLS certificates to verify the website's identity. |

The observed request uses **HTTPS**, ensuring that all communication between the browser and the Python server is encrypted and secure.

---

## Conclusion

The browser successfully retrieved the Python homepage by sending an HTTP **GET** request over a secure **HTTPS** connection. The request completed in **32.74 ms**, with a **Time to First Byte (TTFB)** of **12.38 ms**, demonstrating efficient server performance. Modern browsers often reuse existing secure connections, which is why separate DNS lookup, TCP connection, and TLS handshake timings may not appear in the Timing tab.

Overall, the Network panel in Chrome DevTools provides valuable insights into the complete HTTP request/response cycle and helps developers analyze website performance.

---

## Evidence

### Screenshot of Chrome DevTools (Network Tab)

> Add your screenshot to the repository inside an `images/` folder and reference it like this:

```md
![Network Timing](images/network-timing.png)
```

Example project structure:

```
HTTP-Request-Response-Cycle/
│
├── README.md
└── images/
    ├── network-timing.png
    └── network-headers.png
```