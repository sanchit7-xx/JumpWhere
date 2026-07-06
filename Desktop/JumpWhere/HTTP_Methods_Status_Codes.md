# Explore HTTP Methods and Status Codes with a Public API

**Name:** Sanchit Kumar  
**Course:** Web Technologies / Computer Networks  
**Tool Used:** Python Requests Library  
**Public API:** https://httpbin.org

---

# Objective

The objective of this experiment is to understand the HTTP methods **GET, POST, PUT, and DELETE**, observe their response status codes, trigger common client errors (404 and 400), and understand which HTTP methods are idempotent.

---

# GET Request

### URL

```
https://httpbin.org/get
```

### Python Code

```python
import requests

response = requests.get("https://httpbin.org/get")

print(response.status_code)
print(response.json())
```

### Request Body

None

### Status Code

**200 OK**

### Explanation

The GET request successfully retrieves information from the server. Since the request is valid, the server returns **200 OK**.

---

# POST Request

### URL

```
https://httpbin.org/post
```

### Python Code

```python
import requests

data = {
    "name": "Sanchit",
    "course": "B.Tech"
}

response = requests.post(
    "https://httpbin.org/post",
    json=data
)

print(response.status_code)
print(response.json())
```

### Request Body

```json
{
    "name": "Sanchit",
    "course": "B.Tech"
}
```

### Status Code

**200 OK**

### Explanation

The POST request sends new data to the server. Httpbin echoes the submitted data and therefore returns **200 OK**.

---

# PUT Request

### URL

```
https://httpbin.org/put
```

### Python Code

```python
import requests

data = {
    "id": 1,
    "name": "Updated User"
}

response = requests.put(
    "https://httpbin.org/put",
    json=data
)

print(response.status_code)
print(response.json())
```

### Request Body

```json
{
    "id": 1,
    "name": "Updated User"
}
```

### Status Code

**200 OK**

### Explanation

The PUT request updates an existing resource. Httpbin returns the submitted data with a **200 OK** response.

---

# DELETE Request

### URL

```
https://httpbin.org/delete
```

### Python Code

```python
import requests

response = requests.delete("https://httpbin.org/delete")

print(response.status_code)
print(response.json())
```

### Request Body

None

### Status Code

**200 OK**

### Explanation

The DELETE request asks the server to delete a resource. Httpbin simulates this action and returns **200 OK**.

---

# Triggering a 404 Error

### URL

```
https://httpbin.org/status/404
```

### Python Code

```python
import requests

response = requests.get(
    "https://httpbin.org/status/404"
)

print(response.status_code)
```

### Status Code

**404 Not Found**

### Explanation

The requested resource does not exist on the server, so the server returns **404 Not Found**.

---

# Triggering a 400 Error

### URL

```
https://httpbin.org/status/400
```

### Python Code

```python
import requests

response = requests.get(
    "https://httpbin.org/status/400"
)

print(response.status_code)
```

### Status Code

**400 Bad Request**

### Explanation

The server returns **400 Bad Request** to indicate that the request is invalid or malformed.

---

# Summary of Status Codes

| Status Code | Meaning | Explanation |
|--------------|---------|-------------|
| 200 OK | Success | The request was processed successfully. |
| 400 Bad Request | Client Error | The request was invalid or malformed. |
| 404 Not Found | Client Error | The requested resource could not be found. |

---

# Idempotent HTTP Methods

| Method | Idempotent | Reason |
|----------|------------|--------|
| GET | ✅ Yes | Repeating the request does not change the resource. |
| POST | ❌ No | Repeating the request may create multiple resources. |
| PUT | ✅ Yes | Sending the same update repeatedly results in the same final state. |
| DELETE | ✅ Yes | Deleting the same resource multiple times leaves it deleted. |

---

# Why Idempotency Matters

Idempotent methods are important because they can be safely retried if a network failure occurs. Repeating an idempotent request does not produce unintended side effects, making web applications more reliable.

---

# Conclusion

This experiment demonstrated the use of the four primary HTTP methods: GET, POST, PUT, and DELETE using the Httpbin public API. Each request returned the expected HTTP status code. The experiment also showed how client-side errors such as **400 Bad Request** and **404 Not Found** are generated. Finally, it highlighted that **GET, PUT, and DELETE are idempotent methods**, while **POST is generally not**, which is important when designing reliable REST APIs.

---

