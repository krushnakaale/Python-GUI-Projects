from grade_logic import calculate
r=calculate([('English',88),('Mathematics',94),('Science',82)])
for n,m,p in r['rows']: print(f'{n:16} {m:5g}/100   PASS')
print(f"\nTotal: {r['total']:g}/{r['maximum']}\nPercentage: {r['percentage']:.2f}%\nGrade: {r['grade']} | PASS")
