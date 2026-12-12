import csv, random, datetime as dt, os, sys

OUT = sys.argv[1]
random.seed(7)
KST = "+09:00"
TODAY = dt.date(2026, 12, 12)
D = lambda s: dt.date.fromisoformat(s)

def ts(d, h, m):
    return f"{d.isoformat()} {h:02d}:{m:02d}:00{KST}"

def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(["" if v is None else v for v in r])
    print(f"{name}: {len(rows)}")

# ---------- exercises ----------
EX = [
    # id, name, posture, kind, reps, hold, guide, anim
    ("quad_set", "허벅지에 힘주기", "lying", "hold", 10, 5, "누워서 무릎 뒤로 바닥을 꾹 누르세요. 다섯까지 버팁니다.", "quad_set"),
    ("ankle_pump", "발목 까딱이기", "lying", "count", 20, None, "누워서 발끝을 몸 쪽으로 당겼다가 쭉 미세요.", "ankle_pump"),
    ("slr", "다리 펴고 들어 올리기", "lying", "count", 10, None, "무릎을 쭉 편 채로 다리를 천천히 들어 올리세요.", "slr"),
    ("heel_slide", "발뒤꿈치 미끄러뜨리기", "lying", "count", 10, None, "발뒤꿈치를 바닥에 댄 채 엉덩이 쪽으로 천천히 당기세요.", "heel_slide"),
    ("knee_ext", "의자에 앉아 무릎 펴기", "chair", "count", 10, None, "의자에 깊이 앉아 무릎을 쭉 펴고 천천히 내리세요.", "knee_ext"),
    ("sit_stand", "의자에서 일어나기", "chair", "count", 8, None, "팔을 가슴에 모으고 천천히 일어났다가 앉으세요.", "sit_stand"),
    ("heel_raise", "의자 잡고 발뒤꿈치 들기", "standing", "count", 10, None, "의자 등받이를 잡고 발뒤꿈치를 들었다가 내리세요.", "heel_raise"),
    ("one_leg", "의자 잡고 한 발 서기", "standing", "hold", 3, 10, "의자를 잡고 한 발을 살짝 들어 열까지 버팁니다.", "one_leg"),
]
write("exercises.csv",
      ["id", "name", "posture", "kind", "default_reps", "hold_sec", "guide_text", "anim_key"], EX)
EXD = {e[0]: e for e in EX}

# ---------- patients (모두 가상) ----------
P = {
    "p1": "11111111-1111-4111-8111-111111111111",
    "p2": "22222222-2222-4222-8222-222222222222",
    "p3": "33333333-3333-4333-8333-333333333333",
    "p4": "44444444-4444-4444-8444-444444444444",
    "p5": "55555555-5555-4555-8555-555555555555",
}
PAT = [
    (P["p1"], "가상 가람", "000-0000-0001", "left", "무릎 재활(가상)", "10:00", "normal", "l", ts(D("2026-11-07"), 9, 30)),
    (P["p2"], "가상 나래", "000-0000-0002", "right", "무릎 재활(가상)", "09:00", "slow", "xl", ts(D("2026-11-03"), 14, 10)),
    (P["p3"], "가상 다솜", "000-0000-0003", "both", "허리 재활(가상)", "16:00", "very_slow", "xl", ts(D("2026-12-01"), 11, 0)),
    (P["p4"], "가상 라온", "000-0000-0004", "right", "고관절 재활(가상)", "19:30", "normal", "m", ts(D("2026-11-20"), 15, 40)),
    (P["p5"], "가상 마루", "000-0000-0005", "left", "어깨·근력 재활(가상)", "08:30", "slow", "l", ts(D("2026-12-12"), 10, 20)),
]
write("patients.csv",
      ["id", "name", "hospital_phone", "surgery_side", "condition", "alarm_time", "speech_rate", "font_size", "created_at"], PAT)

# ---------- patient_exercises ----------
PEX = {
    "p1": [("quad_set", True, 10), ("slr", True, 10), ("heel_slide", True, 10), ("knee_ext", True, 12),
           ("sit_stand", True, 8), ("heel_raise", True, 10), ("one_leg", False, 3), ("ankle_pump", True, 20)],
    "p2": [("quad_set", True, 10), ("slr", True, 8), ("knee_ext", True, 10), ("sit_stand", True, 6)],
    "p3": [("ankle_pump", True, 15), ("quad_set", True, 8), ("heel_slide", True, 8), ("knee_ext", False, 8)],
    "p4": [("ankle_pump", True, 20), ("heel_slide", True, 10), ("knee_ext", True, 10), ("sit_stand", True, 8),
           ("heel_raise", True, 10), ("one_leg", True, 3)],
    "p5": [("ankle_pump", True, 20), ("knee_ext", True, 10), ("sit_stand", True, 6)],
}
rows = []
for k, lst in PEX.items():
    for i, (ex, en, reps) in enumerate(lst, 1):
        rows.append((P[k], ex, str(en).lower(), reps, i))
write("patient_exercises.csv", ["patient_id", "exercise_id", "enabled", "reps", "sort_order"], rows)

def enabled(k):
    return [ex for ex, en, _ in PEX[k] if en]

# ---------- 시나리오별 운동 계획 ----------
# (날짜, mode, 이벤트목록[(운동, 통증단계)], 하기싫어요[(reason, choice)])
# 통증: 2=조금(half) 3=꽤(skip) 4=많이(stop)
PLAN = {
    # p1: 꾸준한 사용자, 오늘까지 연속 기록 진행 중
    "p1": [
        ("2026-11-08", "full", [], []), ("2026-11-09", "full", [], []), ("2026-11-10", "full", [("slr", 2)], []),
        ("2026-11-12", "full", [], []), ("2026-11-13", "half", [], [("pain", "half")]),
        ("2026-11-15", "full", [], []), ("2026-11-16", "full", [], []), ("2026-11-17", "full", [("sit_stand", 3)], []),
        ("2026-11-19", "full", [("quad_set", 2)], []), ("2026-11-20", "full", [], []), ("2026-11-22", "short2", [], [("bored", "short2")]),
        ("2026-11-23", "full", [], []), ("2026-11-24", "full", [], []), ("2026-11-26", "full", [("heel_raise", 2)], []),
        ("2026-11-28", "full", [], [("better", "none")]),  # 설명 듣고 그래도 운동함
        ("2026-12-01", "full", [], []),
        ("2026-12-04", "full", [], []), ("2026-12-05", "full", [("slr", 2)], []), ("2026-12-06", "full", [], []),
        ("2026-12-07", "full", [], []), ("2026-12-08", "full", [("knee_ext", 2)], []), ("2026-12-09", "full", [], []),
        ("2026-12-10", "full", [("heel_slide", 3)], []), ("2026-12-11", "full", [], []), ("2026-12-12", "full", [], []),
    ],
    # p2: 점점 뜸해지다 12-07 이후 5일 쉼 → '짧게 시작' 버튼 시험
    "p2": [
        ("2026-11-04", "full", [("quad_set", 2)], []), ("2026-11-05", "full", [], []), ("2026-11-07", "full", [("slr", 2)], []),
        ("2026-11-10", "full", [("slr", 3)], []), ("2026-11-12", "half", [], [("pain", "half")]),
        ("2026-11-15", "full", [("sit_stand", 3)], []), ("2026-11-19", "short2", [], [("better", "short2")]),
        ("2026-11-24", "lying_only", [], [("fear_fall", "lying_only")]), ("2026-11-27", "short2", [], [("bored", "short2")]),
        ("2026-12-02", "full", [("knee_ext", 4)], []),  # 많이 아픔 → 중단
        ("2026-12-07", "short2", [], [("pain", "short2")]),
    ],
    # p3: 신규 사용자, 누워서만 위주, 통증 이벤트 다수
    "p3": [
        ("2026-12-01", "full", [("ankle_pump", 2)], []), ("2026-12-02", "full", [("heel_slide", 2)], []),
        ("2026-12-04", "lying_only", [], [("fear_fall", "lying_only")]), ("2026-12-05", "full", [("quad_set", 3)], []),
        ("2026-12-07", "half", [("heel_slide", 2)], [("pain", "half")]), ("2026-12-09", "full", [("heel_slide", 4)], []),
        ("2026-12-10", "lying_only", [], [("fear_fall", "lying_only")]), ("2026-12-11", "full", [("quad_set", 2)], []),
    ],
    # p4: 들쭉날쭉, 저녁 운동, 기록이 그대로 유지되는 경우
    "p4": [
        ("2026-11-21", "full", [], []), ("2026-11-22", "full", [("heel_raise", 2)], []), ("2026-11-25", "full", [("one_leg", 3)], []),
        ("2026-11-29", "short2", [], [("bored", "short2")]), ("2026-12-01", "full", [], []),
        ("2026-12-03", "full", [("sit_stand", 2)], []), ("2026-12-08", "short2", [], []),  # 4일 쉰 뒤 짧게 시작
        ("2026-12-10", "full", [("knee_ext", 3)], []), ("2026-12-11", "full", [], []),
    ],
}
# 운동 없이 '하기 싫어요'만 누르고 끝낸 날 (choice=none)
SKIP_ONLY = {
    "p1": [("2026-11-21", "bored"), ("2026-11-30", "better")],
    "p3": [("2026-12-06", "fear_fall")],
    "p2": [("2026-11-21", "better"), ("2026-12-04", "bored"), ("2026-12-09", "pain")],
    "p4": [("2026-12-05", "bored"), ("2026-12-06", "pain")],
}
START_HOUR = {"p1": 10, "p2": 9, "p3": 16, "p4": 19}
SEC = lambda ex, reps: reps * (EXD[ex][5] + 2 if EXD[ex][3] == "hold" else 4) + 20

sessions, events, skips = [], [], []
sid = eid = kid = 0
for k, plan in PLAN.items():
    reps = {ex: r for ex, _, r in PEX[k]}
    for day, mode, evs, sk in plan:
        d = D(day)
        h = START_HOUR[k] + random.choice([0, 0, 0, 1, -1])
        m = random.randint(0, 50)
        start = dt.datetime(d.year, d.month, d.day, h, m)
        for reason, choice in sk:
            kid += 1
            t = start - dt.timedelta(minutes=random.randint(1, 3))
            skips.append((kid, P[k], reason, choice, t.strftime("%Y-%m-%d %H:%M:00") + KST))
        exs = enabled(k)
        if mode == "short2":
            exs = exs[:2]
        elif mode == "lying_only":
            exs = [e for e in exs if EXD[e][2] == "lying"]
        sid += 1
        t = start
        done = 0
        stopped = False
        evmap = dict(evs)
        for ex in exs:
            r = reps[ex] // 2 if mode == "half" else reps[ex]
            if ex in evmap:
                lvl = evmap[ex]
                at = t + dt.timedelta(seconds=SEC(ex, r) // 2)
                act = {2: "half", 3: "skip", 4: "stop"}[lvl]
                eid += 1
                events.append((eid, sid, ex, lvl, act, at.strftime("%Y-%m-%d %H:%M:%S") + KST))
                if act == "half":
                    t = at + dt.timedelta(seconds=SEC(ex, r // 2) // 2); done += 1
                elif act == "skip":
                    t = at
                else:
                    stopped = True; break
            else:
                t += dt.timedelta(seconds=SEC(ex, r)); done += 1
        fin = None if stopped else t.strftime("%Y-%m-%d %H:%M:%S") + KST
        if stopped:
            feeling = None
        elif evs:
            feeling = random.choice([2, 3])
        else:
            feeling = random.choice([1, 1, 2] if k in ("p1", "p4") else [1, 2, 2, 3])
        sessions.append((sid, P[k], start.strftime("%Y-%m-%d %H:%M:00") + KST, fin, mode, done, feeling))

# 중간에 그냥 앱을 닫은 기록 (통증 아님) 1건
sid += 1
sessions.append((sid, P["p1"], "2026-11-27 10:12:00" + KST, None, "full", 2, None))

for k, lst in SKIP_ONLY.items():
    for day, reason in lst:
        kid += 1
        skips.append((kid, P[k], reason, "none", ts(D(day), START_HOUR[k], random.randint(0, 50))))

sessions.sort(key=lambda r: r[2])
idmap = {r[0]: i + 1 for i, r in enumerate(sessions)}
sessions = [(idmap[r[0]], *r[1:]) for r in sessions]
events = sorted(((e[0], idmap[e[1]], *e[2:]) for e in events), key=lambda e: e[5])
events = [(i + 1, *e[1:]) for i, e in enumerate(events)]
skips.sort(key=lambda r: r[4]); skips = [(i + 1, *r[1:]) for i, r in enumerate(skips)]

write("sessions.csv", ["id", "patient_id", "started_at", "finished_at", "mode", "done_count", "feeling"], sessions)
write("session_events.csv", ["id", "session_id", "exercise_id", "pain_level", "action", "created_at"], events)
write("skip_reasons.csv", ["id", "patient_id", "reason", "choice", "created_at"], skips)

# ---------- body_checks ----------
BC = {
    "p1": [("2026-11-07", 7, 3), ("2026-11-14", 8, 3), ("2026-11-21", 8, 2), ("2026-11-28", 9, 2), ("2026-12-05", 10, 2), ("2026-12-12", 11, 1)],  # 꾸준히 증가 (+4)
    "p2": [("2026-11-03", 9, 2), ("2026-11-10", 10, 2), ("2026-11-17", 11, 2), ("2026-11-24", 10, 3), ("2026-12-01", 8, 3), ("2026-12-08", 7, 3)],  # 떨어짐 → 긍정 문구 시험
    "p3": [("2026-12-01", 5, 3), ("2026-12-08", 6, 3)],  # 첫 비교
    "p4": [("2026-11-20", 9, 2), ("2026-11-27", 9, 2), ("2026-12-04", 9, 1), ("2026-12-11", 9, 1)],  # 그대로 유지
}
rows, i = [], 0
for k, lst in BC.items():
    for day, n, pain in lst:
        i += 1
        rows.append((i, P[k], day, n, pain))
write("body_checks.csv", ["id", "patient_id", "checked_at", "chair_stands", "pain_level"], rows)
