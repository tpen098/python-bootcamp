from urllib.robotparser import RobotFileParser

rules = """
User-agent: *
Disallow: /admin/
"""

robots = RobotFileParser()
robots.parse(rules.splitlines())

print(robots.can_fetch("*", "https://example.com/menu"))
print(robots.can_fetch("*", "https://example.com/admin/"))
