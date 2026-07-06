from openpyxl import load_workbook
wb = load_workbook('./01_excel/test/scores.xlsx')
sheet = wb.active

# 퀴즈 2는 전부 10점처리하기
for row_num in range(2,sheet.max_row+1):
    sheet.cell(row=row_num, column=4, value=10)

# H열에 총점 (SUM 이용), I열에 성적 정보 추가

sheet['H1'].value='총점'
sheet['I1'].value="성적"

# 총점 90 이상은 A, 80 이상은 B, 70 이상은 C, 나머지는 D
# 다만, 출석이 5 미만인 학생은 총점 상관 없이 F

for row_num in range(2, sheet.max_row+1):
    scores= []
    for col_num in range (2,8):
        value= sheet.cell(row=row_num, column=col_num).value
        scores.append(value)

        total= sum(scores)

        sheet[f'H{row_num}']= total

        attendance= sheet.cell(row=row_num, column=2).value

        if attendance < 5 :
            sheet[f'I{row_num}'].value= 'F'
        elif total >= 90 :
            sheet[f'I{row_num}'].value= 'A'
        elif total >= 80 :
            sheet[f'I{row_num}'].value= 'B'
        elif total >= 70 :
            sheet[f'I{row_num}'].value= 'C'
        else :
            sheet[f'I{row_num}'].value= 'D'
        

# sheet['A3'] = 100
# sheet['A4'] = 200
# sheet['A5'] = 300
# sheet['A6'] = '=sum(A3:A5)'


# for row in sheet.iter_rows(min_row=11): # 제목줄 제외 # iterate : 반복하다
#     if int(row[7].value) >= 80: # 국어 성적이 80점 이상인 경우
#         print(row[0].value, "번 학생은 국어 성적이 매우 우수합니다.")

#-----------------------------------

wb.save('./01_excel/test/scores.xlsx')
wb.close()