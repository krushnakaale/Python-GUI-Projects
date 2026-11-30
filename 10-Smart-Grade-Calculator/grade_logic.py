import math

def calculate(subjects):
    if not subjects:
        raise ValueError('Add at least one subject.')
    rows=[]
    for name, marks in subjects:
        if not name.strip(): raise ValueError('Subject name is required.')
        try: score=float(marks)
        except (ValueError, TypeError): raise ValueError('Enter numeric marks.')
        if not math.isfinite(score) or not 0 <= score <= 100: raise ValueError('Marks must be between 0 and 100.')
        rows.append((name.strip(),score,score>=35))
    total=sum(r[1] for r in rows); percentage=total/len(rows)
    passed=all(r[2] for r in rows)
    grade=next(g for threshold,g in [(90,'A+'),(80,'A'),(70,'B'),(60,'C'),(50,'D'),(35,'E'),(0,'F')] if percentage>=threshold) if passed else 'F'
    return dict(rows=rows,total=total,maximum=100*len(rows),percentage=percentage,grade=grade,passed=passed)
