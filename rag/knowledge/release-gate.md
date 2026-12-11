# Release gate

A build can be released only when all critical and high priority tests pass.
The secret scanner must report no findings and the JUnit evidence file must show at least one test with zero failures and zero errors.
The RAG evaluation must meet its thresholds: hit rate at 3 of at least 0.90 and abstention accuracy of at least 0.75.
Any open Medium or Low defects must be listed with an agreed fix date.
The final go or no-go decision is made by an authorized human reviewer, never by the AI assistant alone.
