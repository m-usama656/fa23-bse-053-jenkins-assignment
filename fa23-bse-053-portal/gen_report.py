import xml.etree.ElementTree as ET, json, os
root = ET.parse('reports/junit.xml').getroot()
s = root if root.tag == 'testsuite' else root.find('testsuite')
total = int(s.get('tests')); failed = int(s.get('failures')) + int(s.get('errors')); skipped = int(s.get('skipped', 0))
cases = []
for c in s.iter('testcase'):
    bad = c.find('failure') is not None or c.find('error') is not None
    cases.append({"name": c.get('name'), "status": "failed" if bad else "passed"})
report = {"job": os.getenv('JOB_NAME'), "build_number": os.getenv('BUILD_NUMBER'), "agent": os.getenv('NODE_NAME'),
          "total": total, "passed": total - failed - skipped, "failed": failed, "tests": cases}
json.dump(report, open('reports/test-report.json', 'w'), indent=2)
print(report)
