''' 202611845 최민솔

모듈3 주 기능
- 화면 레이아웃 구성: 입력 폼(Entry), 버튼, 파일 형식 선택 위젯 등을 갖춘 윈도우 인터페이스 제공
- 표 시각화 (Treeview): 등록된 건강 정보를 엑셀 표 격자 형태로 출력하고 스크롤바 연동
- 이벤트 바인딩: 표의 행 클릭 시 입력창에 데이터가 자동 입력되도록 연동
- 로직 호출 및 피드백: 사용자 액션을 모듈 2(로직)로 전달하고 성공/실패 여부를 안내
'''

import tkinter as tk
from tkinter import ttk, messagebox

# 메인 창 생성 및 화면 크기 설정
root = tk.Tk()
root.title("건강관리 프로그램")

# 화면 크기에 따라 프로그램 창 크기를 조절
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 모니터의 화면 해상도에 따라 프로그램 창 크기를 조절하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: Tkinter에서 화면 해상도를 확인하고 프로그램 창의 최소 크기와 최대 크기를 제한하여 화면 크기에 따라 창 크기를 조절하는 방법 설명해줘.
# 작성일: 2026-11-29
window_width = max(600, min(1000, root.winfo_screenwidth() - 40))
window_height = max(500, min(850, root.winfo_screenheight() - 80))
root.geometry(f"{window_width}x{window_height}")
root.configure(bg="black")

# 프로그램에서 사용할 색상 설정
BG = "black"
BLUE = "steelblue4"
GREEN = "darkgreen"
ORANGE = "chocolate4"
WHITE = "white"
GRAY = "gray"

# 화면에 내용이 많을 경우 스크롤할 수 있도록 Canvas 생성
viewport = tk.Frame(root, bg=BG)
viewport.pack(fill="both", expand=True)

canvas = tk.Canvas(viewport, bg=BG, highlightthickness=0)
scrollbar = ttk.Scrollbar(viewport, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Canvas 안에 실제 화면 내용을 넣을 Frame 생성
content_frame = tk.Frame(canvas, bg=BG)

# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: Canvas 안에 Frame을 배치하여 화면을 스크롤할 수 있도록 구성하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: Tkinter에서 Canvas 안에 Frame을 넣을 때 create_window()가 어떤 역할을 하는지 설명해줘.
# 작성일: 2026-11-29
content_window = canvas.create_window((0, 0), window=content_frame, anchor="nw")

# 화면에 들어있는 내용의 크기에 맞춰 스크롤 범위 설정
def update_scroll_region(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

# 창 크기가 변경되면 내부 화면의 너비도 함께 변경
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 창 크기가 변경될 때 Canvas 안에 있는 Frame의 너비도 함께 변경하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: Tkinter Canvas 안에 넣은 Frame의 너비를 창 크기에 맞게 변경하려면 itemconfigure()를 어떻게 사용해야 하는지 설명해줘.
# 작성일: 2026-11-29
def resize_content(event):
    canvas.itemconfigure(content_window, width=event.width)

# 마우스 휠을 이용해 화면을 위아래로 이동
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 마우스 휠을 이용한 화면 스크롤 기능을 구현하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: Tkinter에서 마우스 휠 이벤트를 이용하여 Canvas 화면을 위아래로 이동시키는 방법과 event.delta의 의미를 설명해줘.
# 작성일: 2026-11-29
def scroll_with_mousewheel(event):
    if event.widget != tree:
        canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")

# 화면 크기 변경 시 스크롤 범위와 내부 너비 조정
content_frame.bind("<Configure>", update_scroll_region)
canvas.bind("<Configure>", resize_content)
canvas.bind_all("<MouseWheel>", scroll_with_mousewheel)

# 프로그램 제목과 설명을 표시하는 상단 화면 구성
header = tk.Frame(content_frame, bg=BLUE, height=85)
header.pack(fill="x", padx=10, pady=10)

tk.Label(
    header, text="BMI 건강관리 프로그램",
    font=("맑은 고딕", 20, "bold"), bg=BLUE, fg=WHITE
).pack(anchor="w", padx=15, pady=(10, 0))

tk.Label(
    header, text="BMI 기반 개인 건강정보 관리 시스템",
    font=("맑은 고딕", 11), bg=BLUE, fg="lightgray"
).pack(anchor="w", padx=15)

# 통계 정보를 보여주는 카드 화면 생성 함수
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 반복되는 통계 화면의 구성 코드를 함수로 만들고 생성된 Label을 반환하여 통계 값을 변경하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: Tkinter에서 통계 카드 화면을 함수로 생성하고, 생성된 Label을 반환하여 나중에 통계 값을 변경할 수 있도록 하는 방법 설명해줘.
# 작성일: 2026-11-29
def create_card(parent, title, color, bg, unit=""):

    card = tk.Frame(parent, bg=bg, height=100)
    card.pack(side="left", fill="x", expand=True, padx=5)
    card.pack_propagate(False)

    # 카드 제목 표시
    tk.Label(
        card, text=title, bg=bg, fg="gray",
        font=("맑은 고딕", 11)
    ).pack(anchor="w", padx=10, pady=8)

    # 통계 결과를 표시할 Label 생성
    value_label = tk.Label(
        card, text="0", bg=bg, fg=color,
        font=("맑은 고딕", 20, "bold")
    )
    value_label.pack(anchor="w", padx=10)

    # 통계 값의 단위 표시
    tk.Label(card, text=unit, bg=bg, fg="gray").pack(anchor="w", padx=10)

    return value_label

# 버튼을 생성하고 기능을 연결하는 함수
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 여러 버튼에 반복되는 생성 코드를 함수로 만들고 버튼을 눌렀을 때 실행할 기능을 연결하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: Tkinter에서 버튼을 생성하는 함수를 만들고 command에 전달된 함수를 버튼 클릭 시 실행하도록 연결하는 방법 설명해줘.
# 작성일: 2026-11-29
def create_button(parent, text, color, command=None):

    btn = tk.Button(
        parent, text=text, bg=color, fg=WHITE,
        activebackground=color, activeforeground=WHITE,
        font=("맑은 고딕", 13, "bold"),
        relief="flat", height=2, cursor="hand2",
        command=command
    )

    btn.pack(side="left", fill="x", expand=True, padx=5)

    return btn

# 등록 인원, 평균 BMI, 평균 체중을 표시하는 통계 화면
stats_frame = tk.Frame(content_frame, bg=BG)
stats_frame.pack(fill="x", padx=10)

count_label = create_card(stats_frame, "등록 인원", "dodgerblue", "gray5", "명")
bmi_label = create_card(stats_frame, "평균 BMI", "mediumspringgreen", "gray5")
weight_label = create_card(stats_frame, "평균 체중", "darkorange", "gray5", "kg")

# 등록된 건강정보를 표 형태로 보여주는 화면
tk.Label(
    content_frame, text="등록된 건강정보",
    bg=BG, fg=WHITE, font=("맑은 고딕", 15, "bold")
).pack(anchor="w", padx=12, pady=12)

table_frame = tk.Frame(content_frame, bg=BG)
table_frame.pack(fill="both", expand=True, padx=10, pady=5)

# 표에 표시할 항목 설정
columns = (
    "식별번호",
    "이름",
    "성별",
    "키",
    "몸무게",
    "BMI",
    "비만도"
)

# Treeview를 이용해 건강정보를 표 형태로 출력
tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=7)

# 각 열의 제목과 너비, 정렬 방식 설정
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=130, anchor="center")

# 표의 세로 스크롤바 생성 및 연결
scroll_y = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scroll_y.set)

# 표의 가로 스크롤바 생성 및 연결
scroll_x = ttk.Scrollbar(table_frame, orient="horizontal", command=tree.xview)
tree.configure(xscrollcommand=scroll_x.set)

# 표와 스크롤바 배치
tree.grid(row=0, column=0, sticky="nsew")
scroll_y.grid(row=0, column=1, sticky="ns")
scroll_x.grid(row=1, column=0, sticky="ew")

# 표의 크기가 창 크기에 맞춰 조절되도록 설정
table_frame.grid_rowconfigure(0, weight=1)
table_frame.grid_columnconfigure(0, weight=1)

# 표의 디자인 설정
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview", background="black", foreground="white",
    fieldbackground="black", rowheight=35,
    font=("맑은 고딕", 11)
)

style.configure(
    "Treeview.Heading", background="gray10",
    foreground="white", font=("맑은 고딕", 11, "bold")
)

# 표의 행 선택 시 색상 변경
style.map(
    "Treeview",
    background=[("selected", "steelblue4")],
    foreground=[("selected", "white")]
)

# 검색 및 관리 기능을 위한 화면 구성
tk.Label(
    content_frame, text="검색 및 관리",
    bg=BG, fg=WHITE, font=("맑은 고딕", 15, "bold")
).pack(anchor="w", padx=12, pady=12)

search_frame = tk.Frame(content_frame, bg=BG)
search_frame.pack(fill="x", padx=10)

# 검색어를 입력할 Entry 생성
search_entry = tk.Entry(
    search_frame, bg="gray15", fg=WHITE,
    insertbackground=WHITE, font=("맑은 고딕", 11),
    relief="flat"
)
search_entry.pack(side="left", fill="x", expand=True, ipady=8)

# 이름 또는 식별번호를 이용해 건강정보 검색
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 리스트에 저장된 건강정보를 검색어와 비교하여 이름 또는 식별번호를 기준으로 검색하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: 파이썬 리스트에 저장된 튜플 데이터에서 이름이나 식별번호에 검색어가 포함되어 있는지 확인하고 Treeview에 결과를 출력하는 방법 설명해줘.
# 작성일: 2026-11-29
def search_record():

    keyword = search_entry.get().strip()

    # 검색어가 입력되지 않은 경우 안내 메시지 출력
    if keyword == "":
        messagebox.showinfo("안내", "검색어를 입력해주세요.")
        return

    # 기존 표의 내용을 삭제한 후 검색 결과 출력
    tree.delete(*tree.get_children())

    for data in records:
        if keyword in data[0] or keyword in data[1]:
            tree.insert("", "end", values=data)

    # 검색 결과가 없는 경우 안내 메시지 출력
    if len(tree.get_children()) == 0:
        messagebox.showinfo("검색 결과", "검색 결과가 없습니다.")

# 등록된 모든 건강정보를 표에 다시 출력
def show_all_records():

    tree.delete(*tree.get_children())

    for data in records:
        tree.insert("", "end", values=data)

# 검색과 전체 조회 버튼 생성
create_button(search_frame, "검색", BLUE, search_record)
create_button(search_frame, "전체 조회", "gray20", show_all_records)

# 등록된 건강정보를 저장할 리스트와 식별번호 변수
records = []
next_number = 1

# 키와 몸무게를 이용해 BMI와 비만도 계산
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: BMI 계산 공식을 적용하고 조건문을 이용하여 계산 결과에 따른 비만도를 분류하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: 파이썬에서 키와 몸무게를 이용해 BMI를 계산하고 if문을 사용하여 저체중, 정상, 과체중, 비만으로 분류한 뒤 두 값을 반환하는 함수 설명해줘.
# 작성일: 2026-11-29
def calculate_bmi(height, weight):

    # BMI 계산 공식 적용
    bmi = weight / ((height / 100) ** 2)

    # BMI 값에 따라 비만도 분류
    if bmi < 18.5:
        status = "저체중"
    elif bmi < 23:
        status = "정상"
    elif bmi < 25:
        status = "과체중"
    else:
        status = "비만"

    # BMI 값은 소수점 둘째 자리까지 반환
    return round(bmi, 2), status

# 등록된 건강정보를 이용해 통계 값 갱신
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: 리스트에 저장된 건강정보를 반복문으로 확인하여 등록 인원과 평균 BMI 및 몸무게를 계산하고 화면에 갱신하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: 파이썬 리스트에 저장된 튜플 데이터를 반복문으로 확인하여 BMI와 몸무게의 합계를 구하고 평균값을 계산한 뒤 Tkinter Label에 표시하는 방법 설명해줘.
# 작성일: 2026-11-29
def update_stats():

    # 현재 등록된 인원 수 계산
    count = len(records)

    count_label.config(text=str(count))

    # 등록된 정보가 없으면 통계 값을 0으로 표시
    if count == 0:
        bmi_label.config(text="0")
        weight_label.config(text="0")
        return

    # 등록된 사람들의 BMI와 몸무게 합계 계산
    total_bmi = 0
    total_weight = 0

    for data in records:
        total_bmi += float(data[5])
        total_weight += float(data[4])

    # 합계를 인원수로 나누어 평균값 표시
    bmi_label.config(text=str(round(total_bmi / count, 2)))
    weight_label.config(text=str(round(total_weight / count, 2)))

# 입력된 건강정보를 등록하고 BMI 계산 결과 반환
def register_record():

    global next_number

    # 입력창에서 이름, 성별, 키, 몸무게 가져오기
    name = name_entry.get().strip()
    gender = gender_entry.get().strip()
    height = height_entry.get().strip()
    weight = weight_entry.get().strip()

    # 입력값이 비어 있는 경우 등록하지 않음
    if name == "" or gender == "" or height == "" or weight == "":
        messagebox.showwarning("입력 오류", "모든 항목을 입력해주세요.")
        return

    # 키와 몸무게를 숫자로 변환하고 입력값 검사
    # AI 사용 주석
    # AI 종류: ChatGPT (GPT-6)
    # AI 사용 목적: 사용자 입력값을 숫자로 변환하고 잘못된 입력이 발생했을 때 예외 처리를 이용하여 프로그램이 종료되지 않도록 하는 방법을 이해하기 위해 사용함.
    # 사용한 프롬프트: 파이썬에서 try와 except ValueError를 사용하여 키와 몸무게 입력값이 숫자인지 확인하고 0 이하의 값도 검사하는 방법 설명해줘.
    # 작성일: 2026-11-29
    try:
        height = float(height)
        weight = float(weight)

        # 키와 몸무게가 0 이하인 경우 등록하지 않음
        if height <= 0 or weight <= 0:
            messagebox.showwarning("입력 오류", "키와 몸무게는 0보다 커야 합니다.")
            return

    except ValueError:
        # 숫자가 아닌 값을 입력한 경우 안내 메시지 출력
        messagebox.showwarning("입력 오류", "키와 몸무게는 숫자로 입력해주세요.")
        return

    # BMI와 비만도 계산
    bmi, status = calculate_bmi(height, weight)

    # 등록 순서에 따라 식별번호 생성
    patient_id = f"P{next_number:04d}"
    next_number += 1

    # 건강정보를 하나의 튜플로 묶어서 저장
    data = (
        patient_id,
        name,
        gender,
        height,
        weight,
        bmi,
        status
    )

    # 리스트에 건강정보 추가하고 표에 출력
    records.append(data)
    tree.insert("", "end", values=data)

    # 등록된 정보에 맞춰 통계 갱신
    update_stats()

    # 등록 결과와 BMI 계산 결과 안내
    messagebox.showinfo(
        "등록 완료",
        f"등록이 완료되었습니다.\nBMI: {bmi}\n비만도: {status}"
    )

    # 등록 후 입력창 초기화
    clear_entry()

# 입력창에 작성된 내용을 삭제하는 함수
def clear_entry():

    name_entry.delete(0, tk.END)
    gender_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)

# 표에서 선택한 건강정보를 입력창에 불러오기
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: Treeview에서 선택한 행의 데이터를 가져와 각 입력창에 다시 넣는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: Tkinter Treeview에서 선택한 행의 데이터를 tree.selection()과 tree.item()을 이용해 가져오고 Entry 입력창에 표시하는 방법 설명해줘.
# 작성일: 2026-11-29
def select_record(event):

    selected = tree.selection()

    # 선택된 행이 없으면 함수 종료
    if not selected:
        return

    # 선택한 행의 건강정보 가져오기
    data = tree.item(selected[0], "values")

    # 기존 입력값을 지우고 선택한 정보 입력
    clear_entry()

    name_entry.insert(0, data[1])
    gender_entry.insert(0, data[2])
    height_entry.insert(0, data[3])
    weight_entry.insert(0, data[4])

# 선택한 건강정보를 수정하고 BMI 재계산
def update_record():

    selected = tree.selection()

    # 수정할 행을 선택하지 않은 경우 안내
    if not selected:
        messagebox.showwarning("수정 오류", "수정할 정보를 표에서 선택해주세요.")
        return

    # 입력창에서 수정할 정보 가져오기
    name = name_entry.get().strip()
    gender = gender_entry.get().strip()
    height = height_entry.get().strip()
    weight = weight_entry.get().strip()

    # 입력값이 비어 있는 경우 수정하지 않음
    if name == "" or gender == "" or height == "" or weight == "":
        messagebox.showwarning("입력 오류", "모든 항목을 입력해주세요.")
        return

    # 키와 몸무게를 숫자로 변환하고 입력값 검사
    try:
        height = float(height)
        weight = float(weight)

        # 키와 몸무게가 0 이하인 경우 수정하지 않음
        if height <= 0 or weight <= 0:
            messagebox.showwarning("입력 오류", "키와 몸무게는 0보다 커야 합니다.")
            return

    except ValueError:
        # 숫자가 아닌 값을 입력한 경우 안내 메시지 출력
        messagebox.showwarning("입력 오류", "키와 몸무게는 숫자로 입력해주세요.")
        return

    # 선택된 행의 식별번호 가져오기
    selected_item = selected[0]
    patient_id = tree.item(selected_item, "values")[0]

    # 수정된 키와 몸무게를 이용해 BMI 재계산
    bmi, status = calculate_bmi(height, weight)

    # 수정된 건강정보를 튜플로 저장
    updated_data = (patient_id,name,gender,height,weight,bmi,status)

    # 리스트에서 기존 정보를 찾아 수정된 정보로 교체
    # AI 사용 주석
    # AI 종류: ChatGPT (GPT-6)
    # AI 사용 목적: enumerate()를 이용해 리스트의 인덱스와 데이터를 함께 확인하고 식별번호를 기준으로 기존 건강정보를 수정하는 방법을 이해하기 위해 사용함.
    # 사용한 프롬프트: 파이썬에서 enumerate()를 이용하여 리스트에 저장된 튜플 데이터를 반복문으로 확인하고 특정 식별번호와 일치하는 데이터를 찾아 수정하는 방법 설명해줘.
    # 작성일: 2026-11-29
    for index, record in enumerate(records):
        if record[0] == patient_id:
            records[index] = updated_data

            # 표의 해당 행을 수정된 정보로 변경
            tree.item(selected_item, values=updated_data)

            # 수정된 정보에 맞춰 통계 갱신
            update_stats()

            # 수정 결과 안내
            messagebox.showinfo(
                "수정 완료",
                f"정보가 수정되었습니다.\nBMI: {bmi}\n비만도: {status}"
            )

            # 수정 후 입력창 초기화
            clear_entry()
            return

    # 식별번호를 찾지 못한 경우 오류 메시지 출력
    messagebox.showerror("수정 오류", "선택한 정보를 찾을 수 없습니다.")

# 표에서 행을 선택하면 입력창에 정보를 불러오도록 연결
# AI 사용 주석
# AI 종류: ChatGPT (GPT-6)
# AI 사용 목적: Treeview에서 행을 선택했을 때 해당 이벤트가 발생하고 지정한 함수가 실행되도록 연결하는 방법을 이해하기 위해 사용함.
# 사용한 프롬프트: Tkinter에서 tree.bind("<<TreeviewSelect>>", 함수)를 이용하여 표에서 행을 선택했을 때 함수를 실행하는 이벤트 바인딩 방법 설명해줘.
# 작성일: 2026-11-29
tree.bind("<<TreeviewSelect>>", select_record)

# 건강정보 입력 화면 구성
tk.Label(
    content_frame, text="건강정보 입력",
    bg=BG, fg=WHITE, font=("맑은 고딕", 15, "bold")
).pack(anchor="w", padx=12, pady=10)

form_frame = tk.Frame(content_frame, bg="gray10")
form_frame.pack(fill="x", padx=10, pady=5)

# 입력 항목의 이름과 Entry를 생성하는 함수
def create_entry(parent, label):

    tk.Label(
        parent, text=label, bg="gray10", fg=WHITE,
        font=("맑은 고딕", 10)
    ).pack(side="left", padx=5)

    # 입력값을 작성할 Entry 생성
    entry = tk.Entry(
        parent, bg="gray20", fg=WHITE,
        insertbackground=WHITE, relief="flat", width=12
    )

    entry.pack(side="left", padx=5, ipady=6)

    return entry

# 이름, 성별, 키, 몸무게 입력창 생성
name_entry = create_entry(form_frame, "이름")
gender_entry = create_entry(form_frame, "성별")
height_entry = create_entry(form_frame, "키(cm)")
weight_entry = create_entry(form_frame, "몸무게(kg)")

# 등록 버튼 생성 및 등록 기능 연결
tk.Button(
    form_frame, text="등록", bg=GREEN, fg=WHITE,
    activebackground=GREEN, activeforeground=WHITE,
    font=("맑은 고딕", 10, "bold"),
    relief="flat", width=12, height=1,
    cursor="hand2", command=register_record
).pack(side="left", padx=5, ipady=6)

# 건강정보 수정 버튼 생성
update_frame = tk.Frame(content_frame, bg=BG)
update_frame.pack(fill="x", padx=10, pady=5)
create_button(update_frame, "선택 정보 수정", BLUE, update_record)

# 파일 등록 및 저장 기능을 위한 화면 구성
file_frame = tk.Frame(content_frame, bg=BG)
file_frame.pack(fill="x", padx=10, pady=10)

tk.Label(
    file_frame, text="파일 형식 선택",
    bg=BG, fg=WHITE, font=("맑은 고딕", 10)
).pack(side="left", padx=5)

# 파일 형식을 선택할 수 있는 Combobox 생성
file_type = ttk.Combobox(
    file_frame, values=["Excel (.xlsx)", "CSV (.csv)"],
    state="readonly", width=15
)

# 기본 파일 형식 설정
file_type.set("Excel (.xlsx)")
file_type.pack(side="left", padx=5)

# 파일 등록 및 저장 버튼 생성
create_button(file_frame, "파일 등록", "gray20")
create_button(file_frame, "파일 저장", "gray20")

# 프로그램 실행
root.mainloop()