# API testing standards

Every API test must assert the HTTP status code, the response schema and the required fields.
Negative tests cover invalid IDs, missing parameters and malformed JSON, and must expect a safe error body such as {"error": "not_found"} without stack traces.
Authorization tests confirm that a caller without the right role receives 401 or 403.
Write requests must be checked for idempotency: repeating the same request must not create duplicate records.
API timeouts are set to 10 seconds by default; a slower response is treated as a performance defect.
Never call a production endpoint from automated tests.
