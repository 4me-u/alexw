from app.summarizer import summarize

desc = """
<h3>What you'll do</h3>
<ul>
<li>Build scalable APIs</li>
<li>Design system architecture</li>
<li>Mentor junior engineers</li>
</ul>
<h3>Requirements</h3>
<ul>
<li>5+ years Python experience</li>
<li>Strong SQL knowledge</li>
</ul>
<p>Salary: $150,000 - $200,000 per year</p>
"""
resp, reqs, salary = summarize(desc)
assert "Build scalable APIs" in resp, f"resp={resp}"
assert "5+ years" in reqs, f"reqs={reqs}"
assert "150,000" in salary, f"salary={salary}"
print("OK")
