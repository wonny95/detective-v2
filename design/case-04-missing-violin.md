# 사라진 음악 대회 바이올린 — L1-02 B 1차 스토리 기획

> **기록용 기획 — 더 고치지 않는다**(사용자 결정 2026-12-22): 이 사건은 게임에 들어간 1–13스테이지다. 이 문서는 개발 당시의 기획 기록이고, 지금의 대사·흐름·단서는 게임(`index.html`의 사건 데이터)이 기준이다. 무엇을 왜 바꿨는지는 `CHANGELOG.md`에 있다.

**2026-11-04 개발 인계 · 스토리 2차 수정 완료 · 엔진 점검 완료 · 2026-11-07 빠진 대사 확정.** 이후 설계서·대본 수정은 Claude Code와 사용자가 진행하며 Codex는 읽기만 한다. 인계는 바로 개발을 시작하라는 뜻이 아니라 문제 목록을 먼저 사용자에게 보여 주는 점검부터 진행한다는 뜻이다. 2026-11-04 사용자와 합의한 2차 수정을 이 파일에 반영했다([점검 기록](case-04-review.md) 맨 위). 교육 순서 Case 04 B이고, 앱에서는 Case 03으로 나오며 도서관은 Case 04로 민다(사용자 결정). [장면별 기획 화면](case-04-missing-violin.html)을 함께 본다.

## 0. 쉬운 판 (사용자 결정 2026-12-01) — 아래 절보다 우선

앞 사건(Case 01–08)처럼 쉽게 만든다. 아래 절에 남은 니퍼·현·추리 보드 이야기는 이 절이 대신한다.

- **현 이야기 뺌**: 오웬은 대회에서 이기고 싶어 타라의 케이스를 커튼 뒤에 **숨기기만** 했다. 니퍼(대기실 오른쪽 의자 아래), 모모 m5 "Whose cutters are these?", 케이스 열기(끊어진 현), 탐정 생각 think-cutters, 심문의 세 번째 반박(o11·d6·o12·d7)과 d4/o10 "Did you cut the strings?"를 뺐다. 심문은 반박 하나(사용자 결정 2026-12-01, 다음 사건들의 심문 연습으로 짧게 남김): d0 "Owen, did you move Tara's case?" → 오웬 o3 "No. Maybe Momo moved it. Momo went behind the curtain." → 단추나 오웬 소매 사진을 내밀기 → d2 → d2-question → o6 자백 → d5 "Why did you do that?" → o7. 모모 반박(이보 i2)과 o4·d8("I stayed next to the door" 쪽)은 뺐다(모모는 타라의 질문에서 이미 걸러진다).
- **결말**: 탐정 "Owen hid your case behind the curtain."(녹음된 end1의 앞 문장만 잘라 씀) → "Here is your violin." → 타라 "Thank you for finding my violin and telling me what happened." 끝. "I'm sorry about your strings.", 타라의 "My poor strings…"는 뺐다.
- **질문 줄임(20 → 15, 2026-12-02에 9로 다시 줄임 — 아래 소매 절)**: 타라 t5(언제 알았나), 오웬 o8(왜 거기)·o2(마지막으로 본 때), 이보 i3(왜 남았나)·i4(무대에서 어떻게 봤나)를 뺐다. 순서: 타라 t0 → t1 → t2 → t4, 오웬 o1 → o9, 이보 i1 → (핍 p1 뒤) i2. 받아 적기 보기는 그대로.
- **추리 보드 없음**: 모두의 이야기를 다 받아 적고 케이스·단추를 챙기고 오웬의 소매를 보면, 탐정이 "Let's go back to Tara."라고 생각하고 로비의 타라가 "Who took my violin?"이라고 묻는다(쌍둥이 사건의 테리, 화단 사건의 올리와 같은 방식). 고르는 말: "It was Owen." / "It was Momo." / "It was Ivo.". 오웬이면 탐정이 "There was a gold button under the curtain. Owen's sleeve is missing a button."이라고 말하고 바로 대기실에서 오웬 심문으로. 틀리면 "Hmm… that doesn't fit. Let me look again."(화단 사건 녹음을 그대로 씀) 뒤 타라에게 다시 말을 걸면 바로 다시 묻는다(사용자 결정 2026-12-20). 처음 고른 답이 별에 반영된다.
- **소매 확인이 메인 풀이**(사용자 결정 2026-12-02): 커튼 아래 금색 단추를 주운 뒤 세 사람의 소매를 보는 것이 범인을 가리는 풀이다(오웬은 금색 단추 하나가 없음, 이보는 어두운 단추, 모모는 은색 단추). 세 사람 소매를 모두 봐야 타라가 묻는다. 시간 추리 줄기를 뺐다: 오웬 o9(모모가 공구함을 들고 커튼 뒤로), 이보 i2(조명이 다시 켜졌을 때), 모모 m3(커튼 뒤에 갔니?)·m4(무엇을 들고 갔니?), 핍 p2(누군지 봤니?). 핍의 대사는 그대로 둔다(핍이 단추까지 볼 수는 없음, 사용자 결정). 질문은 9개였다(2026-12-02 아래 절에서 8개로).
- **소매는 사진 없이 살펴보기**(사용자 결정 2026-12-20): 세 사람의 소매를 누르면 탐정이 관찰 한 줄(hall:f4·stage:ivo-sleeves·backstage:momo-sleeves)만 말하고 사진은 찍히지 않는다. 세 사람 소매를 모두 봐야 타라가 묻는 것은 그대로. 심문에서 내미는 정답은 소지품의 금색 단추 하나뿐이고, 화면 위 심문 증거 표시도 단추만 센다(`0 / 1`). 이 사건에는 사진 증거가 없다. 아래 본문의 sleeve-photo는 모두 이 결정으로 없어졌다.
- **질문 8개, 심문 반박은 오웬의 o1**(사용자 결정 2026-12-02, "1-B, 2"): 이보 i1 "Where were you after rehearsal?"을 뺐다(풀이에 안 쓰임, 이보는 소매 확인으로만 걸러짐; 이보는 인사와 소매 보기만). 질문: 타라 t0·t1·t2·t4, 오웬 o1, 모모 m1·m2, 핍 p1. 심문의 오웬 주장을 o3 "Maybe Momo moved it…" 대신 **o13 "No. I stayed next to the door the whole time."**(오웬 o1에서 들은 거짓말을 다시 함, 녹음 `audio/violin/owen-o13.mp3`, Miles) → 금색 단추나 오웬 소매 사진 → d2 "This gold button was under the curtain. One button on your sleeve is missing."(2026-12-17, 사실만) → d2-question "Why was this button under the curtain?" → o6 자백.
- **노트**: 노트는 들리는 대로 적는다(사용자 결정 2026-12-15, 이 사건에는 2026-12-19 적용): 대답의 문장을 그대로 쓰고 빈칸만 비운다. 아래 노트 표의 메모 문장(“Momo did not see a violin”처럼 탐정이 바꿔 쓴 것)은 예전 형식이고, 빈칸 단어는 그대로다. 지금 문장은 `index.html`의 `notes`가 기준이다.
- **모두에게 같은 질문 "Did you see a violin?"**(사용자 결정 2026-12-02, 위 절 다음): 오웬 o1·이보 i1·모모 m1을 핍 p1과 같은 "Did you see a violin?"으로 바꾸고, 대답은 "No."로 시작한다. 오웬 "No. I stayed next to the door the whole time."(심문의 o13과 같은 문장), 이보 "No. I was next to the music stand on the stage."(이보 i1을 다시 넣음, 질문 9개), 모모 "No. I fixed the light next to the ladder. It went out after rehearsal." 노트 첫 줄은 "- <이름> did not see a violin", 빈칸은 그대로(19 → 23칸).
- **타라는 다른 인물을 모른다**(사용자 결정 2026-12-02): 타라 t4 "Who did you see before you left?"를 뺐다. 타라에게는 t0 → t1만 묻고, t1 뒤 케이스 사진을 받으면 탐정이 **"Let's ask everyone in the music hall."**(연주회장 안의 모두에게 물어보자, 녹음 `detective-think-ask.mp3`)라고 생각하고 그때 오웬·이보·모모가 나타난다. 질문 7개(타라 2·오웬 1·이보 1·모모 2·핍 1), 빈칸 17칸.
- **사진을 받으면 우산처럼 크게 보인다**(사용자 요청 2026-12-20): 소지품에 들어간 뒤 사진 전체가 화면에 열리고, 그 위에서 탐정의 달 스티커 줄과 "Let's ask everyone in the music hall."이 나온다. 닫으면 로비.
- **타라 t2 뺌, 사진은 손에서 받는다**(사용자 결정 2026-12-02, 우산처럼): 타라 t2 "What does your case look like?"와 그 노트 줄(There is · yellow moon · on)을 뺐다. t1 채점 뒤 타라가 **Here's a photo of my case.**라고 하며 사진을 두 손에 들고 내민다(그림 `tara-give`). 빛나는 사진을 누르면 소지품 Photo from Tara로 들어가고, 탐정이 **There is a yellow moon sticker on this case.**라고 말한 뒤 think-ask(오웬·이보·모모 등장)가 나온다. 사진은 확대해서 살피지 않고 찍지도 않는다(사진 속 사진이므로).
- **학습 표현 강조**(사용자 결정 2026-12-02, 1B·2·3): 탐정 말풍선·질문 버튼·노트 Q 줄에 위치 표현(in·on·under·next to·behind)과 There is·There are를 꿀색 칩으로(다른 인물 말풍선은 칩 없음). 표현이 없던 살펴보기 4줄을 바꿈: 거울 There is a big mirror on the wall. My hat looks fine. / 옆 가림막 The side curtain is open. There is a ladder behind it. / 현수막 There is a long banner over the stage. / 대걸레 양동이 There is a mop bucket next to the wall.
- **새 녹음이 필요한 줄**(아직 없음, 브라우저 목소리로 나옴): 타라 "Who took my violin?", 탐정 "It was Owen." · "It was Momo." · "It was Ivo." · 위의 단추 줄 · "Let's go back to Tara."

노트는 탐정이 들은 사실을 정리하는 짧은 메모다. NPC의 대답 전체를 따옴표로 옮기지 않는다. 빈칸의 ID·정답·순서는 유지하며, 대명사·장소 표현의 원형이 빈칸인 경우에만 화자를 명시하고 해당 표현을 짧게 인용한다. 실제 대답과 음성은 지문 보기에서 그대로 확인한다.

## 1. 의뢰와 진실 — 제작자용

- **의뢰인**은 출연자 족제비 타라다. 오전 리허설에서 바이올린을 연주한 뒤 케이스에 다시 넣어 출연자 대기실의 왼쪽 의자 옆에 두고 로비에 갔다. 돌아왔을 때 없어져 대회 전에 찾아 달라고 부탁한다.
- **풀 의문**은 검은색에 노란 달 스티커가 있는 케이스가 어디에 있으며 누가 일부러 숨기고 현을 끊었는가다.
- **진실**. 오웬은 대회에서 이기려고 타라의 연주를 막으려 했다. 타라가 자리를 비운 동안 혼자 있는 대기실에서 모모에게 빌린 니퍼로 바이올린의 현 네 줄을 끊고, 모모가 사다리에 오른 틈에 케이스를 준비실 커튼 뒤로 옮겼다. 옮기는 중 오른쪽 소매가 커튼 고리에 걸려 민무늬 금색 단추가 떨어졌다. 오웬은 줄곧 대기실 문 옆에 있었다고 거짓말한다. 현이 끊어진 상태는 발견 즉시 확인하지만, 누가 끊었는지는 소지품·목격담·소매를 대조한 뒤 오웬의 자백으로 확정한다.
- **해결**은 검은 물건의 정체, 모모의 동시점 위치, 오웬의 단추와 거짓 진술, 니퍼의 대여 사실과 남은 줄 조각을 함께 검증하는 것이다. 케이스와 단추를 소지품으로 챙긴 뒤 타라에게 바이올린을 보여 줘 소유와 파손 상태를 확인한다. 탐정이 오웬의 주장을 반박해 은닉과 현 파손을 확인하고, 마지막에 타라에게 결과를 설명하며 바이올린을 돌려준다.

### 사건이 일어난 순서

타라는 오전 리허설에서 바이올린을 연주한다. 끝난 뒤 악기를 케이스에 다시 넣어 대기실 왼쪽 의자 옆에 두고 로비로 간다. 오웬은 자기 악보대를 고치겠다는 핑계로 조명 작업을 준비하던 모모에게 니퍼를 빌린다. 실제 악보대 수리는 새로운 사건이나 단서가 아니며, 빌린 이유는 심문에서 오웬의 말로만 듣는다. 타라가 자리를 비우자 오웬은 혼자 있는 대기실에서 케이스를 열어 빌린 니퍼로 현 네 줄을 끊고 닫아 둔다. 니퍼는 재킷 안에 넣는다. 그동안 모모는 검은 공구함을 들고 커튼 뒤에서 예비 전구를 꺼내고 공구함은 선반 아래에 둔 뒤 사다리에 오른다. 오웬은 모모가 사다리 위에서 조명만 보는 틈을 노린다. 모모가 무대 쪽 문 옆에서 전구를 갈고 작업등 하나가 다시 켜지는 바로 그 순간, 오웬이 케이스를 커튼 뒤로 옮기고 대기실로 돌아온다. 무대 위 이보는 모모를, 옆 통로 핍은 문 너머로 케이스만 본다. 타라가 돌아와 케이스를 찾으며 두 의자 아래를 살필 때는 아직 니퍼를 꺼내지 않았다. 타라가 의뢰하러 로비로 나간 뒤 오웬은 니퍼를 오른쪽 의자 다리 아래에 밀어 넣는다. 날에는 짧은 현 조각이 남는다. 이후 모모는 커튼 밖 사다리 근처에서 작업을 마무리하며 보관 선반으로 다시 들어가지 않는다. 조사할 때 오웬은 대기실에서 무대 연습 차례를 기다리고, 이보는 무대 가장자리 악보대 옆에서 연습한다. 핍은 옆 통로 문가에 있다.

모모의 커튼 뒤 출입과 공구함은 실제 조사 과정에서 드러난다. 이보·핍의 목격을 연결하기 전에는 모모도 유력하게 의심할 수 있다. 단추의 소유자와 범인·동기를 증거 이름표나 알림으로 알려 주지 않는다.

## 2. 학습 목표와 열쇠 표현

중1 2단원 A에서 배운 **there is / there are, in / on / under, next to / behind**를 새로운 사건에 적용한다. 각 표현은 실제 영어 음성 대사에서 세 번 이상 듣는다. 예습·질문 선택지·노트 인용·번역은 횟수에 넣지 않는다. 탐정의 현장 관찰과 심문도 음성 대사다.

| 표현 | 사건에서 쓰이는 맥락 |
|---|---|
| there is / there are | 케이스·단추·소매·의자·예비 전구·끊어진 현을 확인한다. |
| in | 대기실과 케이스 안을 구별한다. |
| on | 스티커와 소매 단추, 무대·사다리 위의 위치를 비교한다. |
| under | 이미 찾아본 의자 아래, 공구함이 있는 선반 아래, 단추가 떨어진 커튼 아래를 구별한다. |
| next to | 케이스의 마지막 위치와 조사 대상·조명의 위치를 설명한다. |
| behind | 모모의 커튼 뒤 출입과 케이스의 은닉·발견을 연결한다. |

예습은 사건 밖 물건으로 표현을 소개한다. 한국어 해석은 실제 게임에서 해석 버튼으로 확인한다.

## 3. 인물·장소·발견 조건

| 인물 | 현재 만나는 곳 | 복장과 역할 |
|---|---|---|
| Tara Ferret / 족제비 타라 | 음악회관 로비 | 연주복을 입은 출연자·의뢰인. 검은 케이스와 노란 달 스티커, 마지막 위치를 설명한다. |
| Owen Dog / 강아지 오웬 | 출연자 대기실 | 민무늬 금색 단추가 달린 연주복 재킷을 입는다. 현재 오른쪽 소매 단추가 없다. 케이스를 숨겼지만 줄곧 문 옆에 있었다고 주장한다. |
| Ivo Goat / 염소 이보 | 대회 무대 · 가장자리 악보대 옆 | 연주복을 입은 출연자·목격자. 무대에서 연습하며 조명이 다시 켜지는 순간 모모를 사다리 위에서 봤다. |
| Momo Mole / 두더지 모모 | 무대 옆 준비실 · 사다리 근처 | 작업복을 입은 조명 담당자. 검은 공구함을 들고 커튼 뒤에서 전구를 꺼냈다. 유력한 조사 대상이며, 두 목격담을 대조하면 케이스 운반자가 될 수 없음을 알게 된다. |
| Pip Sparrow / 참새 핍 | 무대 옆 통로 | 대회 자원봉사자. 조명이 켜질 때 검은 케이스가 옮겨지는 것을 봤다. 운반자·스티커는 보지 못했다. |

탐정은 다람쥐다. 새 친구 다섯 명은 소풍·우산 인물과 겹치지 않는다.

| 장소 | 조사와 역할 |
|---|---|
| 음악회관 로비 | 타라의 의뢰·제공 사진·현 파손 확인·심문 뒤 보고와 반환 |
| 출연자 대기실 | 빈 자리·문 옆에서 기다리는 오웬의 대화·현재 소매 촬영·탐정 주도 심문 |
| 대회 무대 | 가장자리 악보대 옆 이보의 대화·준비실 사다리를 볼 수 있는 시야·핍 목격 뒤 재방문 |
| 준비실 | 사다리 근처 모모의 대화·작업등과 사다리·공구함·커튼 뒤 케이스와 단추. 왼쪽 문간 안쪽(옆 통로)에 핍의 실루엣만 보인다. |
| 옆 통로 | 통로 문가 핍의 목격담. 지도에 없고 준비실 왼쪽 문간의 화살표 버튼으로 오간다(모모 m2 기록 뒤, 크리스마스 창고 뒷문과 같은 방식). 오른쪽 문 너머로 준비실의 빨간 커튼이 보인다. 대걸레 양동이·목도리를 살펴본다(2026-11-17 사용자 결정). |

무대 옆 준비실의 긴 커튼이 보관 장비 선반을 가린다. 커튼 뒤 바닥에 케이스가 있고, 커튼 아래 바닥에 단추가 떨어져 있다. 준비실 입구 가까이에 작업등과 사다리가 있다. 무대 위 악보대에서는 출입문 너머 사다리와 작업등이 보인다. 통로 문가에서는 커튼으로 들어가는 동선이 보인다. 핍은 일하다가 조명이 켜지자 고개를 들어 문 너머로 케이스만 잠깐 보았다. 오웬이 통로를 건널 때는 보지 못했고, 운반자와 스티커도 확인하지 못했다.

### 배경 4곳의 인물 배치

| 배경 | 조사 중 인물 위치 | 주변 구도와 연결 |
|---|---|---|
| 음악회관 로비 | 타라 · 대회 안내판 옆 | 안내판과 벤치. 대기실로 이어지는 출입구. |
| 출연자 대기실 | 오웬 · 통로로 나가는 문 옆 | 문 옆 의자 두 개와 왼쪽 의자의 빈 케이스 자리. 오른쪽 의자 다리 아래에는 니퍼가 있다. 문에서 맞은편 준비실 입구와 커튼 쪽 동선이 보인다. |
| 대회 무대 | 이보 · 무대 가장자리 악보대 옆 | 열린 출입문 너머 준비실 사다리와 작업등이 보인다. 커튼 뒤 바닥은 보이지 않는다. |
| 준비실 / 옆 통로 | 모모 · 준비실 안 사다리 근처 / 핍 · 옆 통로(따로 그린 배경) | 준비실에는 문간 안쪽에 핍의 어두운 실루엣만 보인다(핍 그림을 칠해 문간에 맞춰 자름). 모모가 커튼과 바닥 단서를 가리지 않게 한다. 핍은 m2 기록 뒤 준비실 문간의 화살표로 옆 통로에 가서 만난다. |

준비실의 두 문은 각각 무대와 옆 통로로 통하고, 대기실은 옆 통로에 연결된다. 이보와 핍은 서로 다른 문 쪽에서 관찰한다. 배경은 각자의 시야를 확인하는 데 쓰고, 범행 시점과 알리바이는 대화 기록을 대조해 판단한다. 조사 중 인물은 각자 제자리에 머문다. 타라는 파손 확인 뒤에도 로비에 머문다.

의뢰인 첫인사 뒤에는 타라 t0 의뢰 질문만 보인다. t0 채점 뒤 t5 분실 시점 질문이 열리고, t5 채점 뒤 타라 t1·t4가 열리고, t1 채점 뒤 t2가 열린다(t3 “Where did you look?”은 2026-11-24 사용자 결정으로 뺌: 풀이에 쓰이지 않고, 의자가 문 옆이라는 것은 대기실 그림과 의자 관찰 대사 hall:f1로 안다). t1은 대기실의 빈 케이스 자리, t4는 대기실의 강아지·무대의 염소·준비실의 두더지와 해당 장소를 발견한다. t1만 마쳐 대기실을 먼저 열었으면 t4 채점 전까지 오웬은 보이지 않고 빈 자리·의자·니퍼만 조사한다(2026-11-07 사용자 결정). 각자 인사한 뒤 이름을 안다. 모모 m2 채점 뒤 핍과 대화하고, 핍 p1 채점 뒤 커튼 조사와 이보 i2 질문이 열린다. 커튼 뒤 케이스를 열어 끊어진 현을 확인하고 케이스째 소지품으로 챙긴다. 바닥의 금색 단추도 별도 소지품으로 챙긴다. 단추 습득으로 오웬·이보·모모의 의복을 각자 있는 곳에서 살펴볼 수 있다. 비교할 인물과 방문 순서는 플레이어가 고른다. 오웬의 빠진 단추를 발견하면 현재 소매를 촬영한다(필수). 다른 인물의 촬영·전원 확인은 필수가 아니다. 케이스를 챙기고 현 파손을 관찰하면 로비에서 소지품의 바이올린을 타라에게 보여 주며 상태를 확인할 수 있다. 이보의 질문은 추리 전까지 마치면 된다. 아직 반환하지 않고 심문 동안 소지한다. 심문과 의뢰인 보고 뒤 반환한다. 니퍼는 대기실 오른쪽 의자 아래에서 별도 소지품으로 습득한다. 니퍼 소지·현 파손 관찰·모모 m4 기록·오웬 첫인사를 확인하면 모모 m5가 열린다. m5 채점으로 니퍼의 소유·대여 진술을 기록한다. 추리가 열리는 조건은 8절의 목록 하나로 정한다. 추리가 끝나면 추리판 끝 버튼 오웬 심문 시작으로 심문한다(사용자 결정). 인물·장소 발견 뒤 자동 이동하지 않는다.

오웬·이보는 각각 조사 질문 4개, 모모는 니퍼 대여 질문을 포함해 5개를 갖는다. 타라 5개와 핍 2개를 합쳐 총 20개다(타라 t3을 뺌, 2026-11-24). 이보 i2는 핍 p1 채점 뒤, 모모 m3는 m1·오웬 o9 채점 뒤, m4는 m3·오웬 o9 채점 뒤, 모모 m5는 니퍼 소지·현 파손 관찰·m4 기록·오웬 첫인사 뒤에만 보인다. 잠긴 재방문 질문 때문에 첫 방문 대화가 막히지 않게 한다. 오웬 o8은 o1 뒤, 이보 i3은 i1 뒤, i4는 i2 뒤, 핍 p2는 p1 뒤에 열린다. 나머지 질문과 증거 수집은 가능한 순서로 진행한다. 인물은 각 장소의 제자리에 고정되고, 사건 정보는 대화·현장 증거로 발견한다.

질문 선행 조건: 타라 t2 ← t1, 오웬 o8 ← o1, 이보 i3 ← i1, 이보 i4 ← i2, 모모 m3 ← m1과 오웬 o9, 모모 m4 ← m3와 오웬 o9, 핍 p2 ← p1. 이보 i2의 기존 핍 p1 조건은 유지한다. 준비실부터 가면 모모 m1·m2를 기록하고 나올 수 있다. 잠긴 m3·m4·m5 때문에 이동이 막히지 않는다. 오웬 목격담을 기록한 뒤 모모에게 돌아와 후속 질문을 묻는다. 각 대화는 그 방문에 열린 질문을 마치면 끝나며, 다른 장소의 질문을 요구하는 조건으로 대화를 가두지 않는다.

## 4. 장면 1 — 타라의 의뢰와 케이스 표식

첫인사는 인사와 자기소개만 한다. 첫 선택지 t0 “How can I help you?”의 대답으로 의뢰를 듣고 받아 적는다. 탐정은 처음에는 리허설을 알지 못한다. 분실을 인식한 시점을 묻는 t5에 답하면서 타라가 리허설과 로비 방문을 처음 언급한다. t5 채점 뒤 장소와 마주친 친구를, t1 채점 뒤 물건 특징과 찾아본 곳을 묻는다. 노트 빈칸은 대답에서 실제로 들리는 말만 쓴다.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| tara:g1 | 타라 | **Hello, Detective. I'm Tara.** / 안녕, 탐정. 난 타라야. |

| ID | 질문 선택지 / 답변 음성 · 영어 / 한국어 | 노트 빈칸 · 역할 |
|---|---|---|
| tara:t0 | **How can I help you?** / 무엇을 도와줄까?<br>타라: **My violin is missing. Can you find it before the contest?** / 바이올린이 없어졌어. 대회 전에 찾아줄 수 있어? | • Tara's violin is [missing]<br>• asked me to [find] it before the contest → 첫 질문 · 의뢰 기록 뒤 t5 해금  |
| tara:t5 | **When did you notice your violin was missing?** / 언제 바이올린이 없어진 걸 알았니?<br>타라: **I played it at rehearsal. It was gone when I came back from the lobby.** / 리허설에서 연주했어. 로비에 갔다 돌아왔더니 없어졌어. | • Tara played it at [rehearsal]<br>• gone when she returned from the [lobby] → t0 채점 뒤 · 리허설과 로비 방문을 처음 알게 됨  |
| tara:t1 | **Where did you leave it?** / 어디에 두었니?<br>타라: **I left it in its case, next to the left chair in the waiting room.** / 케이스에 넣어서 출연자 대기실 왼쪽 의자 옆에 두었어. | • Tara left it [in] its case<br>• [next to] the left chair in the [waiting room] → t5 채점 뒤 · 정답 기록 → 출연자 대기실 발견  |
| ~~tara:t2~~ (2026-12-02 뺌) | **What does your case look like?** / 케이스는 어떻게 생겼니?<br>타라: **There is a yellow moon sticker on my black case.** / 내 검은 케이스에는 노란 달 스티커가 있어. | • [There is] a [yellow moon] sticker [on] Tara's black case → t1 채점 뒤 · 타라 제공 케이스 사진  |
| tara:t4 | **Who did you see before you left?** / 자리를 비우기 전에 누구를 봤니?<br>타라: **A dog in the waiting room, a goat on stage, a mole backstage. I don't know their names.** / 대기실의 강아지, 무대 위의 염소, 무대 뒤의 두더지를 봤어. 이름은 몰라. | • [dog]: waiting room<br>• [goat]: stage<br>• [mole]: backstage<br>• Tara does not know their names → t5 채점 뒤 · 친구들과 무대·준비실 발견  |

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| tara:photo-give | 타라 | **Here's a photo of my case.** / 내 케이스 사진이야. |
| tara:photo | 탐정 | **There is a yellow moon sticker on this case.** / 이 케이스에는 노란 달 스티커가 있네. |

(2026-12-02부터: t1 뒤 타라가 사진을 손에 들고 내밀고, 플레이어가 눌러 받는다. 위 결정 참고.) 타라 t2 뒤 타라가 케이스 사진을 건넨다. “Here's a photo of my case.”와 탐정의 사진 관찰 대사 동안 실제 사진을 화면에 보여 주고, 플레이어가 대사를 넘길 때까지 유지한다. 사진과 말풍선은 서로 가리지 않으며, 대화가 끝나거나 현장으로 나가면 사진 표시를 닫는다. 사진은 증거 사진이 아니라 **소지품**(Photo from Tara)으로 받는다(2026-11-17 사용자 결정: 심문에서 내밀지 않으므로 "사진은 심문 증거만" 규칙에 따라 촬영하지 않는다). 검은색과 노란 달은 타라의 물건을 확인하는 기준이다.

## 5. 장면 2 — 각자의 장소에서 만나는 세 친구

타라가 케이스를 두었던 왼쪽 의자 옆은 비어 있다. 의자 두 개와 빈 바닥을 클릭하면 hall:f1을 듣는다(선택 관찰). 대기실에서 오웬을, 무대에서 이보를, 준비실에서 모모를 만나 각각 인사하고 진술을 듣는다. 권장 방문 순서는 대기실 → 무대 → 준비실·통로이며, 열린 장소는 직접 골라 방문한다. 의뢰 때 받은 사진은 케이스의 검은색과 노란 달 스티커를 확인하는 자료다.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| hall:f1 | 탐정 | **There are two chairs next to the door. The case isn't there.** / 문 옆에 의자가 두 개 있어. 케이스는 없네. |

### 오웬 — 출연자 대기실 · 조사 질문 4개

탐정이 타라의 바이올린에 관해 묻겠다고 말한 뒤 조사를 시작한다. 위치 → 기다린 이유 → 케이스를 마지막으로 본 때 → 수상한 사람을 봤는지 순서로 묻는다. 탐정은 이동 방향을 먼저 정하지 않고, 오웬의 답변에서 커튼 뒤로 간 동선을 처음 듣는다. 오웬은 모모의 공구함 운반을 가리키지만, 줄곧 문 옆에 있었다는 자기 진술은 유지한다.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| owen:g1 | 오웬 | **Oh, hello. I'm Owen.** / 어, 안녕. 난 오웬이야. |
| detective:owen-open | 탐정 | **I'd like to ask about Tara's violin.** / 타라의 바이올린에 관해 물어보고 싶어. |
| owen:g2 | 오웬 | **I'll tell you what I can.** / 내가 아는 건 말해 줄게. |

| ID | 질문 선택지 / 답변 음성 · 영어 / 한국어 | 노트 빈칸 · 역할 |
|---|---|---|
| owen:o1 | **Where were you after rehearsal?** / 리허설 뒤 어디에 있었니?<br>오웬: **I stayed next to the door the whole time.** / 난 줄곧 문 옆에 있었어. | • Owen stayed [next to] the door the [whole time] → 첫 방문 · 채점 뒤 o8 해금  |
| owen:o8 | **Why were you there?** / 왜 거기 있었니?<br>오웬: **I waited for my turn.** / 내 차례를 기다렸어. | • Owen waited for his [turn] → o1 채점 뒤 · 기다린 이유  |
| owen:o2 | **When did you last see Tara's case?** / 타라의 케이스를 마지막으로 언제 봤니?<br>오웬: **Next to the chair, before Tara went to the lobby.** / 타라가 Lobby로 가기 전, 의자 옆에서 봤어. | • Tara's case: next to the chair<br>• before Tara went to the [lobby] → 첫 방문 · 타라가 자리를 비우기 전 위치  |
| owen:o9 | **Did you see anything strange?** / 이상한 걸 봤니?<br>오웬: **Momo, the stage helper, carried a black toolbox behind the curtain.** / 무대 일을 돕는 모모가 검은 공구함을 들고 커튼 뒤로 갔어. | • Momo carried a [black toolbox]<br>• [behind] the curtain → 첫 방문 · 모모 m3·m4 후속 질문의 선행 정보  |

### 이보 — 대회 무대 · 조사 질문 4개

위치 → 무대에 남은 이유 → 그곳에서 보인 범위를 먼저 묻는다. 문 너머 사다리와 조명이 보였다는 진술로 목격의 시야를 확인한다. 핍 p1을 기록한 뒤 돌아와 이보 i2로 같은 순간을 묻는다. 이보는 처음 방문에 질문 세 개, 다시 방문에 질문 한 개를 갖는다.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| ivo:g1 | 이보 | **Hello, I'm Ivo.** / 안녕, 난 이보야. |
| detective:ivo-open | 탐정 | **I'm looking for Tara's violin.** / 타라의 바이올린을 찾고 있어. |
| ivo:g2 | 이보 | **Of course. What would you like to know?** / 물론이야. 무엇이 궁금하니? |

| ID | 질문 선택지 / 답변 음성 · 영어 / 한국어 | 노트 빈칸 · 역할 |
|---|---|---|
| ivo:i1 | **Where were you after rehearsal?** / 리허설 뒤 어디에 있었니?<br>이보: **I was next to the music stand on the stage.** / 무대 위 악보대 옆에 있었어. | • Ivo: [next to] the [music stand]<br>• [on] the [stage] → 무대 위에서 연습한 위치  |
| ivo:i3 | **Why did you stay on stage?** / 왜 무대에 남아 있었니?<br>이보: **I wanted to practice the last part once more before the contest.** / 대회 전에 마지막 부분을 한 번 더 연습하고 싶었어. | • Ivo wanted to [practice] the [last part]<br>• once more before the contest → i1 채점 뒤 · 리허설 뒤에도 무대에 남은 이유  |
| ivo:i4 | **How could you see Momo from the stage?** / 무대에서 모모를 어떻게 봤니?<br>이보: **The side curtain was open. I could see the ladder next to the light.** / 옆 가림막이 열려 있었어. 조명 옆 사다리가 보였어. | • [side curtain] was [open]<br>• Ivo could see the [ladder] [next to] the light → i2 채점 뒤(2026-11-17 사용자 결정: i2 다음에 묻는 질문) · 모모를 볼 수 있었던 시야 확인  |
| ivo:i2 | **What did you see when the light came back on?** / 조명이 다시 켜졌을 때 무엇을 봤니?<br>이보: **Momo was on the ladder, next to the light. I was still on the stage.** / 모모는 조명 옆 사다리 위에 있었어. 나는 여전히 무대 위에 있었고. | • when the light came back on:<br>• Momo [on] the [ladder], [next to] the light<br>• Ivo still [on] the [stage] → 핍 p1 채점 뒤 · 같은 시점의 모모 위치 확인  |

### 모모 — 무대 옆 준비실 · 조사 질문 5개

하던 작업과 주변 사람은 첫 방문에 묻는다. 오웬 o9를 기록한 뒤 커튼 뒤 출입과 운반 물건을 후속 질문으로 묻는다. m3는 m1·o9 뒤, m4는 m3·o9 뒤에 열린다. 오웬부터 만났다면 한 방문에서 이어서 물을 수 있다. 모모 m2를 기록하면 핍과 옆 통로를 발견한다.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| momo:g1 | 모모 | **Come in. I'm Momo.** / 들어와. 난 모모야. |
| detective:momo-open | 탐정 | **I'm looking for Tara's violin.** / 타라의 바이올린을 찾고 있어. |
| momo:g2 | 모모 | **Oh, I see. I help with the stage lights.** / 아, 그렇구나. 나는 무대 조명을 돕고 있어. |

| ID | 질문 선택지 / 답변 음성 · 영어 / 한국어 | 노트 빈칸 · 역할 |
|---|---|---|
| momo:m1 | **What did you do after rehearsal?** / 리허설 뒤에 뭘 했니?<br>모모: **I fixed the light next to the ladder. It went out after rehearsal.** / 사다리 옆 조명을 고쳤어. 리허설 뒤에 꺼졌거든. | • Momo [fixed] the light [next to] the ladder<br>• light went out after rehearsal → 첫 방문 · 하던 작업  |
| momo:m3 | **Did you go behind the curtain?** / 커튼 뒤에도 갔니?<br>모모: **Yes. There are spare bulbs on the shelf behind the curtain. I needed one.** / 응. 커튼 뒤 선반에 예비 전구들이 있어. 하나 필요했어. | • [There are] spare [bulbs] on the shelf [behind] the curtain<br>• Momo needed one and went behind the curtain → m1·오웬 o9 채점 뒤 · 커튼 뒤로 들어간 이유  |
| momo:m4 | **What did you carry?** / 무엇을 들고 갔니?<br>모모: **My black toolbox. I put it under the shelf before climbing the ladder.** / 내 검은 공구함이야. 사다리에 올라가기 전에 선반 아래에 두었어. | • Momo's [black toolbox]<br>• put it [under] the shelf before climbing the ladder → m3·오웬 o9 채점 뒤 · 공구함 보관은 사다리 작업 전  |
| momo:m2 | **Who else was nearby?** / 근처에 또 누가 있었니?<br>모모: **Pip was by the side passage. I was busy with the light.** / 핍이 옆 통로에 있었어. 난 조명 일로 바빴어. | • [Pip]: by the side passage<br>• Momo was busy with the [light] → 첫 방문 · 정답 기록 → 옆 통로와 핍 발견  |
| momo:m5 | **Whose cutters are these?** / 이 니퍼는 누구 거야?<br>모모: **They're mine. I lent them to Owen.** / 내 거야. 오웬에게 빌려줬어. | • cutters: Momo's<br>• Momo [lent] them to [Owen] → 니퍼 소지·현 파손 관찰·m4 기록·오웬 첫인사 뒤 재방문  |

각 인물에게 인사한 뒤 탐정이 조사 주제를 짧게 말하고 질문 선택지로 넘어간다. 대화 도입부는 받아쓰기 문항으로 세지 않는다. 이보 i2는 핍 p1 채점 뒤 해금된다. 나머지 질문은 위 순서로 읽으면 자연스럽게 이어지도록 구성한다.

모모는 첫 방문에 열린 질문만 기록하고 이동할 수 있으며, 오웬 o9를 듣지 않았다면 m1·m2를 먼저 묻고 나중에 m3·m4를 묻는다. 조건이 갖춰진 재방문에 m5를 묻는다. 모모 m5의 니퍼 소유·대여는 처음 인사에서 말하지 않고 물건을 보여 주며 물었을 때 듣는다. 모모는 커튼 뒤에 갔던 일을 숨기지 않는다. 검은 공구함은 모모 m4 진술과 선반 아래 현장 소품으로 확인한다. 처음에는 핍이 본 검은 케이스와 혼동할 수 있다.

## 6. 장면 3 — 핍의 목격담과 준비실 조사

조사 중 핍은 **옆 통로**(따로 그린 배경 `assets/places/violin/passage.jpg`)에 서 있다. 준비실에서는 왼쪽 문간 안쪽에 핍의 실루엣만 보이고, 모모 m2를 기록하면 그 문간에 화살표 버튼이 생겨 옆 통로로 간다. 옆 통로 오른쪽 문 너머로 준비실 커튼이 보여, 문 너머로 케이스만 봤다는 진술과 맞는다(2026-11-17 사용자 결정). 옆 통로에서 살펴볼 것: **There is a mop bucket next to the wall.** / 벽 옆에 대걸레 양동이가 있어. · **A long scarf hangs on the hook.** / 긴 목도리가 고리에 걸려 있어.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| pip:g1 | 핍 | **Hi there! I'm Pip.** / 안녕! 난 핍이야. |

| ID | 질문 선택지 / 답변 음성 · 영어 / 한국어 | 노트 빈칸 · 역할 |
|---|---|---|
| pip:p1 | **Did you see a violin?** / 바이올린을 봤니?<br>핍: **No, but someone carried a black case behind the curtain when the light came back on.** / 아니. 하지만 조명이 다시 켜졌을 때 누군가 검은 케이스를 커튼 뒤로 가져갔어. | • Pip did not see a violin<br>• someone carried a [black case] [behind] the curtain<br>• when the light came back on → 정답 기록 → 커튼 뒤 조사 지점·이보 i2 질문 해금  |
| pip:p2 | **Could you see who it was?** / 누군지 봤니?<br>핍: **No. I only saw the case through the door. I couldn't see who carried it.** / 아니. 문 너머로 케이스만 봤어. 누가 들고 갔는지는 못 봤어. | • Pip only saw the case through the [door]<br>• Pip [couldn't] see who carried it → p1 채점 뒤 · 운반자 미확인(2026-11-17 사용자 결정: 묻는 말에 맞게 스티커 대신 운반자) |

한 번 꺼졌다가 다시 켜진 준비실 작업등 하나를 두 사람이 같은 기준으로 말한다. 이보는 사다리 위 모모를, 핍은 그와 동시에 이동하는 검은 케이스를 봤다. 핍은 달 스티커와 운반자를 보지 못했으므로 모모나 오웬을 지목하지 않는다.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| stage:s1 | 탐정 | **There is a case behind the curtain.** / 커튼 뒤에 케이스가 있어. |
| violincase:0 | 탐정 | **There is a yellow moon on the case.** / 케이스에 노란 달이 있어. (닫힌 케이스를 누를 때) |
| stage:s2 | 탐정 | **The yellow moon is on the case. The violin is in it.** / 케이스에 노란 달이 있고 바이올린은 안에 있어. |
| stage:s4 | 탐정 | **There are four strings. All four are broken.** / 현이 네 줄 있어. 네 줄 모두 끊어져 있어. |
| detective:take-case | 탐정 | **I'll take the case with me.** / 케이스를 가져가야겠어. |
| stage:s3 | 탐정 | **There is a gold button under the curtain.** / 커튼 아래에 금색 단추가 있어. |
| detective:take-button | 탐정 | **I'll take this button with me.** / 이 단추를 가져가야겠어. |

바닥의 케이스를 누르면 우산처럼 화면을 가득 채운 확대 화면이 열린다(2026-11-17 사용자 결정). 처음에는 닫힌 케이스, `열기`를 누르면 끊어진 현이 크게 보이는 열린 케이스다. 열린 바이올린을 누르면 s2·s4·take-case를 듣고 케이스가 소지품 violin-case로 들어가 바닥에서 사라진다. 금색 단추도 관찰 뒤 take-button과 함께 소지품 gold-button으로 들어간다. 두 물건에 촬영·플래시·셔터·사진 저장은 없다. 소지품 상세에서 케이스를 열고 닫아 현과 달 스티커를 다시 살핀다. 단추는 실물의 금색과 둥근 모양을 본다. 발견 위치는 관찰 대사로 기록하며 소지품을 받은 뒤 다시 수집되지 않는다.

## 7. 장면 4 — (없앰) 타라에게 바이올린 상태 확인

(2026-11-17 사용자 결정) 케이스를 찾은 뒤 로비에서 타라에게 바이올린을 보여 주는 장면(행동 **Can you check this violin?**, detective:r1·tara:r2·tara:r3·detective:r4)은 없앤다. 중간에 현이 끊어진 소식을 전하면 이야기가 꼬였다. 타라는 범인을 밝힌 뒤 바이올린을 돌려받을 때(9절 끝) 무슨 일이 있었는지 처음 듣는다. 케이스는 그때까지 소지품에 둔다.

이 사건에는 경사가 나오지 않는다(2026-11-17 사용자 결정: 전화 한 통과 심문 동석뿐이라 끼어든 느낌이었다). 경사 연락 행동과 badger:b1·b2·b3, detective:contact-thought·call·call2는 없다.

타라는 연주하러 이동하지 않고 로비에 남는다.

### 대기실 오른쪽 의자 아래의 니퍼

대기실에 방문하면 오른쪽 의자 다리 안쪽 아래에서 작은 니퍼의 손잡이가 보인다. 니퍼는 타라가 두 의자 아래를 찾아본 뒤 오웬이 숨겼다. 타라의 수색 당시에는 재킷 안에 있었으므로 타라 t3와 모순되지 않는다. 탐정이 방문할 때는 처음부터 같은 자리에 있으며 습득 뒤 사라진다. 별도 조사 지점을 눌러 살피고 소지품 wire-cutters로 챙긴다. 날에는 짧게 잘린 현 조각이 끼어 있다. 소지품 이름은 **작은 니퍼**이며 소유자나 범인을 적지 않는다. 촬영하지 않으며 현 조각은 니퍼와 함께 한 소지품으로 보관한다.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| waiting:c1 | 탐정 | **There is a pair of cutters under the right chair.** / 오른쪽 의자 아래에 니퍼가 있어. |
| waiting:c2 | 탐정 | **There is a short piece of string on the blades.** / 날에 짧은 줄 조각이 붙어 있어. |
| detective:take-cutters | 탐정 | **I'll take these cutters with me.** / 이 니퍼를 가져가야겠어. |

니퍼 조각과 끊어진 현의 비교는 플레이어가 한다(2026-11-17 사용자 결정): 탐정의 비교 대사(waiting:c3)와 소지품의 `비교하기`는 없다. 플레이어는 소지품의 니퍼와 열린 케이스를 보고 추리 6번 문항에서 답한다. 사진이나 별도 현 조각 소지품을 추가하지 않는다.

니퍼는 대기실 첫 방문부터 관찰·습득할 수 있다. 모모 m5는 니퍼 소지·현 파손 관찰(stage:s4)·모모 m4 기록·오웬 첫인사를 모두 확인한 뒤에 열린다. 모모의 공구함과 작업 진술을 근거로 모모에게 보여 주며 소유와 대여를 묻는다. 물건 이름이나 습득 알림으로 소유자를 먼저 알려 주지 않는다. 니퍼를 빌린 사실은 사용 가능성을 확인하는 근거이며, 물건을 봤다는 이유만으로 실제 파손을 확정하지 않는다.

## 8. 장면 5 — 단서 비교와 추리

현장 단추를 소지품으로 챙기면 오웬·이보·모모의 옷을 각자 있는 곳에서 살펴볼 수 있다. 어느 후보를 먼저 살펴볼지는 플레이어가 고르고, 탐정이 자동으로 오웬을 지목하거나 화면을 옮기지 않는다. 이름은 자기소개 뒤에만 표시하고 그 인물을 만난 뒤 옷을 살펴볼 수 있다. 전원의 확인·촬영은 진행 조건이 아니다. 세 후보의 소매는 모두 눌러서 촬영해 증거 노트에 남는다(2026-11-17 사용자 결정: 오웬의 소매만 찍히면 촬영 여부가 범인을 알려 준다). 사진 제목은 `Owen's sleeves`·`Ivo's sleeves`·`Momo's sleeves`. 추리·심문에 필요한 것은 현장 단추와 같은 금색 단추·빠진 자리가 있는 오웬의 소매 사진이다. 의복 비교만으로 다른 인물의 범행 가능성 전체를 부정하지 않는다. 이보의 기존 위치 진술·목격담은 수정하지 않는다(사용자 결정).

| 후보 · 현재 장소 | 소매에서 보이는 것 | 기록 방식 |
|---|---|---|
| 오웬 · 대기실 | 왼쪽에는 둥근 금색 단추, 오른쪽에는 빠진 자리와 실 | 소매를 누르면 hall:f4(사진 없음, 2026-12-20) |
| 이보 · 무대 | 양쪽 소매에 납작하고 어두운 단추가 붙어 있음 | 소매를 누르면 stage:ivo-sleeves(사진 없음) · 새 진술·알리바이 없음 |
| 모모 · 준비실 | 작업복 양쪽 소매에 작은 은색 똑딱이 단추가 붙어 있음 | 소매를 누르면 backstage:momo-sleeves(사진 없음) |

단추를 챙긴 뒤 세 후보에게 같은 행동 선택지 **Can I look at your sleeves?** / 소매 좀 봐도 될까? 가 생긴다. 받아쓰기는 없다. 각자의 대답 뒤 소매를 눌러 관찰한다(2026-11-07 사용자 확정).

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| detective:sleeves-ask | 탐정 | **Can I look at your sleeves?** / 소매 좀 봐도 될까? |
| owen:sleeves | 오웬 | **My sleeves? OK.** / 내 소매? 그래. |
| ivo:sleeves | 이보 | **Sure. Take a look.** / 그럼. 봐. |
| momo:sleeves | 모모 | **OK. These are my work clothes.** / 그래. 이건 내 작업복이야. |
| hall:f4 | 탐정 | **One sleeve has a gold button. The button on the other sleeve is missing.** / 한쪽 소매에는 금색 단추가 있어. 다른 쪽 소매의 단추는 없어졌네. |
| stage:ivo-sleeves | 탐정 | **There are dark buttons on both sleeves.** / 양쪽 소매에 어두운 단추가 있어. |
| backstage:momo-sleeves | 탐정 | **There are small silver buttons on both sleeves.** / 양쪽 소매에 작은 은색 단추가 있어. |

세 사람의 소매는 누르면 관찰 한 줄만 나오고 사진은 찍히지 않는다(2026-12-20 사용자 결정). 이보·모모의 줄은 열쇠 표현 횟수에 넣지 않는다.

### 탐정의 생각: 막히지 않게 방향만 짚는다

추리가 열리는 조건을 화면에 쓰지 않으므로 탐정의 생각으로 다음에 할 일만 짚는다. 각 줄은 표의 때에 한 번만 나오고, 받아쓰기는 없다. 정답이나 인물 이름을 말하지 않는다.

| ID | 화자 | 영어 / 한국어 | 나오는 때 |
|---|---|---|---|
| detective:think-sleeves | 탐정 | **I should look at everyone's sleeves.** / 다들 소매를 살펴봐야겠어. | gold-button 습득 직후 |
| detective:think-cutters | 탐정 | **I should ask who owns these cutters.** / 이 니퍼가 누구 건지 물어봐야겠어. | 모모 m5가 열릴 때(니퍼 소지·파손 관찰·m4 기록·오웬 첫인사가 다 갖춰진 순간, 2026-11-07 사용자 결정) |

**추리가 열리는 조건**(2026-11-07 사용자 결정, 2026-11-17 고침, 아래를 모두 갖춰야 한다): 질문 21개 기록(모모 m5 포함), 오웬 소매 사진(sleeve-photo), 소지품 3종(violin-case·gold-button·wire-cutters), 케이스 파손 관찰(stage:s4). (타라 확인 r1–r4는 2026-11-17에 없앰) 소지품 세 물건은 심문이 끝날 때까지 보관한다.

| 순서 | 질문 · 완성 문장 | 보기 | 맞장구 | 힌트 | 근거 |
|---|---|---|---|---|---|
| 1 | **Where was the case hidden?** / 케이스는 어디에 숨겨졌을까?<br>The case was hidden [behind the curtain]. | behind the curtain · under the right chair · on the ladder · in the lobby · next to the left chair · under the shelf | Yes. That is where we found it. / 맞아. 그곳에서 찾았어. | What did Pip see? Where did we find the case? / 핍은 뭘 봤지? 케이스를 어디서 찾았지? | 핍 p1·stage:s1, 소지품 violin-case |
| 2 | **How do we know it is Tara’s case?** / 타라의 케이스인지 어떻게 알았을까?<br>The [yellow moon sticker] matches Tara’s photo. | yellow moon sticker · red star sticker · blue flower sticker · white stripe · green handle · pink ribbon | Yes. The same mark is in the photo. / 맞아. 사진에 같은 표식이 있어. | Look at Tara's photo. Then look at the case. / 타라의 사진을 봐. 그런 다음 케이스를 봐. | 타라 t2·tara:photo·stage:s2, tara-photo와 violin-case |
| 3 | **Why did Momo seem strange?** / 모모가 왜 수상해 보였을까?<br>Momo went [behind the curtain] with a [black toolbox]. | 위치: behind the curtain · in the lobby · on the stage · under the chair · behind the door · next to the bench / 물건: black toolbox · black case · gold button · water bottle · music stand · contest poster | That's why Momo seemed strange. But we don't know yet. / 그래서 모모가 수상해 보였어. 하지만 아직은 몰라. | What did Owen see? What did Momo carry? / 오웬은 뭘 봤지? 모모는 뭘 들고 갔지? | 오웬 o9·모모 m3·m4. 색과 장소가 비슷해 생긴 의심이며 정답 인물을 확정하지 않음 |
| 4 | **Where was Momo when the case moved?** / 케이스가 옮겨질 때 모모는 어디에 있었을까?<br>Momo was [on the ladder]. | on the ladder · on the stage · in the lobby · under the right chair · behind the curtain · in the waiting room | Right. He could not carry the case at that moment. / 맞아. 그 순간에 케이스를 운반할 수는 없었어. | What did Pip say about the light? What did Ivo say? / 핍은 조명에 대해 뭐라고 했지? 이보는 뭐라고 했지? | 핍 p1·이보 i2. 케이스 운반 시점만 판단하며 이보의 기존 위치 설정은 유지 |
| 5 | **Whose clothes match the button?** / 발견한 단추는 누구의 옷과 맞을까?<br>The button matches [Owen’s jacket]. | Owen’s jacket · Ivo’s jacket · Momo’s work clothes | Yes. A matching button remains on the other sleeve. / 맞아. 반대쪽 소매에는 같은 단추가 남아 있어. | Look at the button. Then look at the sleeve photo. / 단추를 봐. 그런 다음 소매 사진을 봐. | gold-button·sleeve-photo·hall:f4. 다른 두 후보의 옷은 선택 관찰이며 추가 알리바이는 아님 |
| 6 | **What is the piece on the cutters?** / 니퍼에 붙은 조각은 무엇일까?<br>The piece on the cutters looks like [a violin string]. | a violin string · a shoelace · a ribbon · a piece of paper · a hair · a leaf | Yes. All four strings on the violin are broken. / 맞아. 바이올린의 현 네 줄이 모두 끊어져 있어. | Look at the cutters. Then open the violin case. / 니퍼를 봐. 그런 다음 바이올린 케이스를 열어 봐. | waiting:c2·stage:s4, 소지품 wire-cutters·violin-case(열어서). 탐정의 비교 대사 대신 플레이어가 고른다(2026-11-17 사용자 결정) |
| 7 | **According to Momo, who borrowed the cutters?** / 모모는 누구에게 니퍼를 빌려줬다고 했을까?<br>Momo said he lent the cutters to [Owen]. | Owen · Ivo · Tara · Pip | That is what Momo said. We still need to ask about the strings. / 모모의 말은 그래. 현에 대해서는 더 물어봐야 해. | Listen to what Momo said about the cutters. / 모모가 니퍼에 대해 한 말을 다시 들어 봐. | 모모 m5·wire-cutters. 대여 진술을 기록하며 오웬의 인정은 심문에서 확인 |
| 8 | **Who should we talk to?** / 누구와 이야기해야 할까?<br>We should talk to [Owen]. | Owen · Ivo · Momo | Right. Let's talk to him. / 맞아. 오웬과 이야기하자. | Think about the button and the cutters. / 단추와 니퍼를 생각해 봐. | Q5·Q6·Q7, gold-button·sleeve-photo·모모 m5. 플레이어가 직접 고른다 |

맞장구 8개는 탐정의 음성이며 정상 진행에서 한 번씩 듣는다. 열쇠 표현 횟수에도 포함한다. Q3은 위치·물건마다 보기 6개, Q6은 물건 보기 6개, Q5·Q7·Q8의 인물 보기는 해당 비교 후보 수만큼 쓴다. 맞장구는 현재 문항만 확인하며 다음 답을 알려 주지 않는다. 힌트는 기존 사건처럼 영어 문장과 해석을 함께 둔다(2026-11-07 사용자 확정). 오답 반응은 **Check the records again.** / 기록을 다시 확인해 봐. 로 통일하고 같은 문항에서 다시 고른다.

## 9. 장면 6 — 탐정이 이끄는 심문

추리를 마치면 추리판 끝 버튼 오웬 심문 시작을 누른다(사용자 결정). 심문은 대기실에서 탐정과 오웬 둘이 한다(2026-11-17 사용자 결정: 경사 없음). 탐정의 생각 뒤 탐정이 묻는다. 다른 인물이 자동으로 탐정을 이동시키지 않는다. d0·d2-question·d6·d4·d5는 탐정의 질문 선택지이며, 대질 뒤 해당 질문 하나를 고르게 한다. 이 심문 질문은 받아쓰기를 추가하지 않는다.

탐정이 심문을 시작한다. 플레이어가 오웬의 주장에 맞는 소지품·진술을 내밀면 탐정이 근거를 짚고 다음 질문을 한다.

오웬의 주장 → 플레이어의 증거 제시 → 탐정의 반박 → 다음 주장 순서로 진행한다. 이보 i2 진술 → 금색 단추 실물 → 현 조각이 남은 니퍼 실물 순서로 내민다. 세 번째 단계는 모모 m5의 대여 진술과 함께 확인한다. 탐정은 이미 기록한 현재 소매 사진과 함께 비교하며 질문한다.

| 대질 | 오웬의 주장 ID | 플레이어가 내밀 근거 | 탐정이 확인할 점 | 반박 ID |
|---|---|---|---|---|
| 1 | owen:o3 | 진술 · 이보 i2 | 핍 p1과 같은 조명 시점에 모모는 사다리 위에 있었다. | detective:d1 |
| 2 | owen:o4 | 소지품 · 커튼 아래에서 주운 금색 단추 | 증거를 내밀기 전에 탐정이 케이스와 의자가 바로 문 옆이었음을 짚는다(d8). 커튼 뒤 단추와 현재 소매의 같은 색·모양·크기와 빠진 단추 자리를 비교하며 문 옆에만 있었다는 주장을 추궁한다. | detective:d8·d2 |
| 3 | owen:o11 | 소지품 · 작은 니퍼 | 모모 m5를 출처와 함께 묻고 오웬 o12에서 대여를 확인한다. 현 조각과 끊어진 현의 유사점을 짚어 파손을 추궁한다. | detective:d6·d7·d4 |

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| detective:question-thought | 탐정 | **I should ask Owen about the button and the cutters.** / 오웬에게 단추와 니퍼에 관해 물어봐야겠어. |
| detective:d0 | 탐정 | **Owen, did you move Tara's case?** / 오웬, 네가 타라의 케이스를 옮겼니? |
| owen:o3 | 오웬 | **No. Maybe Momo moved it. Momo went behind the curtain.** / 아니. 모모가 옮겼을지도 몰라. 모모는 커튼 뒤에 갔잖아. |
| detective:d1 | 탐정 | **Ivo saw Momo on the ladder when the light came back on. Pip saw the case move at that moment.** / 조명이 다시 켜졌을 때 이보는 모모를 사다리 위에서 봤어. 핍은 바로 그때 케이스가 옮겨지는 걸 봤고. |
| owen:o4 | 오웬 | **Then it was someone else. I stayed next to the door.** / 그럼 다른 누군가였겠지. 난 문 옆에 있었어. |
| detective:d8 | 탐정 | **The case was next to the chair. The chair is next to the door. You didn't see anyone?** / 케이스는 의자 옆에 있었어. 의자는 문 옆에 있고. 아무도 못 봤다고? |
| detective:d2 | 탐정 | **This gold button was under the curtain. One button on your sleeve is missing.** / 이 금색 단추는 커튼 아래에 있었어. 네 소매의 단추 하나가 없어. (2026-12-17: 비교 "This matches…"를 사실만으로) |
| detective:d2-question | 탐정 | **Why was this button under the curtain?** / 왜 이 단추가 커튼 아래에 있었을까? |
| owen:o6 | 오웬 | **My sleeve caught on the curtain hook. I hid the case behind the curtain.** / 소매가 커튼 고리에 걸렸어. 내가 케이스를 커튼 뒤에 숨겼어. |
| owen:o11 | 오웬 | **I only moved the case. I didn't break the violin.** / 케이스를 옮겼을 뿐이야. 바이올린을 망가뜨리지는 않았어. |
| detective:d6 | 탐정 | **Momo says he lent you these cutters. Did you borrow them?** / 모모는 네게 이 니퍼를 빌려줬다고 해. 네가 빌렸니? |
| owen:o12 | 오웬 | **Yes, I borrowed them for my music stand. I didn't cut the strings.** / 응, 악보대를 고치려고 빌렸어. 현은 끊지 않았어. |
| detective:d7 | 탐정 | **This piece looks like a broken string from the violin.** / 이 조각은 바이올린의 끊어진 현과 비슷해. |
| detective:d4 | 탐정 | **Did you cut the strings?** / 네가 현을 끊었니? |
| owen:o10 | 오웬 | **Yes. I cut them.** / 응. 내가 끊었어. |
| detective:d5 | 탐정 | **Why did you do that?** / 왜 그랬니? |
| owen:o7 | 오웬 | **I wanted to win. I'm sorry.** / 내가 이기고 싶었어. 미안해. |

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| owen:wrong | 오웬 | **That doesn't explain anything.** / 그걸로는 아무것도 설명이 안 되잖아. |

오답 증거를 내밀면 오웬의 짧은 반응 뒤 같은 주장으로 돌아간다. 이전에 맞힌 단계는 유지한다. 오웬이 모모를 지목하면 이보 진술로 모모의 위치를 확인한다. 오웬이 다시 문 옆에 있었다고 하면 탐정이 케이스도 바로 그 옆이었다고 짚는다(d8, 오웬은 대답하지 않고 플레이어가 증거를 내민다). 이어 현장 단추를 현재 소매와 비교하고 오웬의 동선을 추궁한다. 단추가 걸려 떨어진 경위는 오웬의 자백에서 듣는다.

오웬이 은닉을 인정해도 바이올린을 망가뜨린 일은 부인한다. 니퍼를 내밀면 탐정은 모모의 말임을 밝히며 빌렸는지 묻는다. 오웬은 악보대를 고치려고 빌린 것은 인정하되 현을 끊지는 않았다고 주장한다. 악보대는 대여할 때 쓴 핑계이며 별도 수리 사건·단서를 추가하지 않는다. 탐정은 관찰한 줄 조각과 끊어진 현이 비슷함을 짚고 현을 끊었는지 직접 묻는다. 대여·은닉·소매 흔적·현 조각을 함께 추궁하되 실제 파손과 동기는 자백에서 확인한다. 자백(o7) 뒤에는 녹음 없는 탐정의 생각 **타라에게 알려 주자.** 가 한 번 나오고, 탐정은 로비 이동 버튼을 골라 타라에게 보고·반환한다.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| detective:end1 | 탐정 | **Owen hid your case behind the curtain. He cut the strings.** / 오웬이 네 케이스를 커튼 뒤에 숨겼어. 현도 오웬이 끊었어. |
| detective:end-sorry | 탐정 | **I'm sorry about your strings.** / 현이 그렇게 돼서 안타까워. |
| detective:end2 | 탐정 | **Here is your violin.** / 여기 네 바이올린이야. |
| tara:end1 | 타라 | **Thank you for finding my violin and telling me what happened.** / 바이올린을 찾아 주고 무슨 일이 있었는지 알려 줘서 고마워. |
| tara:end2 | 타라 | **My poor strings... I'll get new strings before the contest.** / 불쌍한 내 현… 대회 전에 현을 새로 갈 거야. |

(2026-11-17 사용자 결정) 탐정은 결과를 전한 뒤 위로한다. 타라는 현이 끊어진 것을 여기서 처음 듣는다(중간의 확인 장면을 없앰). tara:end2는 감정(sad)을 넣어 녹음한다.

“Here is your violin.” 뒤 소지품 violin-case를 골라 건네주면 타라가 감사한다. 반환한 케이스는 소지품에서 빠지고, 단추와 니퍼는 사건 물증으로 보관한다. 현이 그 자리에서 고쳐지거나 타라가 바로 연주하는 연출은 없다. 복습에는 분실 의뢰, 현 파손 발견, 모모를 의심한 이유와 동시 목격, 단추 실물과 소매 비교, 니퍼 대여와 날의 현 조각, 오웬의 은닉·파손 자백, 마지막 반환을 담는다. 범인 사진과 자백 요약은 해결 뒤 공개한다.

## 10. 장소별 단서와 제작 목록

필수 기록은 **사진 1종 + 소지품 3종**이다. 오웬의 현재 소매 사진이 필수다. 타라가 건넨 케이스 사진은 소지품으로 받는다(2026-11-17). 이보·모모의 소매도 살펴보면 찍히지만 필수가 아니다(2026-11-17 사용자 결정). 커튼 뒤에서 발견한 바이올린 케이스와 금색 단추는 실물로 챙긴다. 사람의 진술은 질문 음성과 받아쓰기로 기록한다.

### 음악회관 로비

타라의 의뢰를 듣는 곳이며, 파손 상태 확인과 마지막 보고·반환도 여기서 진행한다.

| 구분·ID | 이름 | 조사 지점과 열리는 때 | 살펴볼 부분과 쓰임 |
|---|---|---|---|
| 소지품 · tara-photo | 타라가 건넨 케이스 사진(Photo from Tara) | 타라 t1 채점 뒤 타라 손의 사진을 눌러 받는 소지품 | 검은 케이스와 노란 달 스티커를 기록한다. 소지품 케이스의 실제 표식과 비교한다. |

- **대화 기록**. 타라 t0 의뢰와 t5·t1–t4, 총 6개 질문. 소지품을 보여 주는 파손 확인은 받아쓰기 없는 행동 선택지다.
- **관찰할 소품**. 포스터·벤치 아래 안내지·탁자 위 프로그램. 선택 클릭 TTS만 나온다. 대회장 분위기로 고친 그림(2026-11-17 사용자 결정)의 진열장 **A gold trophy and some instruments are in the cabinet.** / 진열장에 금색 트로피와 악기들이 있어. · 액자 **There is a photo of an orchestra on the wall.** / 벽에 오케스트라 사진이 있어.
- **대회 안내판(지난 대회 수상 이력)**. 이젤의 안내판을 누르면 우산처럼 화면을 채운 확대 화면이 열린다(작은 그림에서는 글씨가 안 보여도 됨). 안내판은 로비에서 보이는 이젤 그대로(바이올린 그림·금색 리본·손글씨 목록)이고, **LAST YEAR'S WINNERS — 1st Tara Ferret - Violin · 2nd Ivo Goat - Flute · 3rd Owen Dog - Cello · 4th Lily Duck - Piano · 5th Sam Otter - Trumpet · 6th Zoe Owl - Harp · 7th Leo Lion - Drum**가 적혀 있다(사용자 결정: 타라 1등, 오웬 3등, 바이올린만이 아니라 여러 악기를 함께 순위 매긴 대회; 오웬의 악기는 첼로, 2등은 플루트의 이보; 4–7등은 사건과 관계없는 이름, 확대 그림도 로비의 이젤과 같은 모양). 처음 열 때와 안내판을 누를 때 탐정은 **These are last year's winners.** / 작년 수상자들이야. 만 말한다(순위를 비교하거나 동기를 말하지 않음). 사진은 남기지 않는다.
- **조사 흐름**. 의뢰 기록 → 분실 시점·물건·친구들의 장소 확인 → 사진 기록 → 다른 장소 조사 → 소지품 파손 확인 → 심문 → 결과 보고·실물 반환

### 출연자 대기실

타라 t1 채점으로 빈 자리를 조사하고 t4 채점으로 오웬과 대화한다. t4 전에는 오웬이 보이지 않는다.

| 구분·ID | 이름 | 조사 지점과 열리는 때 | 살펴볼 부분과 쓰임 |
|---|---|---|---|
| 사진 · sleeve-photo | 현재 소매 | gold-button 소지품 습득 뒤 의복 비교 | 오웬의 양 소매를 한 장에 담는다. 오른쪽의 빈 자리와 왼쪽에 남은 금색 단추를 금색 단추 실물과 비교한다. |
| 소지품 · wire-cutters | 작은 니퍼 | 대기실 오른쪽 의자 다리 아래. 대기실 방문 뒤 관찰 → 챙기기 | 날에 남은 짧은 현 조각을 살핀다. 모모 m5로 소유·대여 진술을 듣고, 심문 대질 3에서 실물을 내민다(모모 m5 진술을 내밀어도 정답, 2026-11-09 사용자 결정). |

- **대화 기록**. 오웬 질문 4개. 기다린 이유·케이스 목격·모모의 공구함 운반·거짓 위치 주장.
- **관찰할 소품**. 의자와 빈 바닥·거울·물병. 대기실 출입문에서 통로 건너 준비실 입구와 커튼 쪽 동선이 보인다. 고친 그림의 걸이 **A bow tie and a scarf hang on the hooks.** / 고리에 나비넥타이와 목도리가 걸려 있어. · 트럼펫 **A trumpet stands next to the music stand.** / 보면대 옆에 트럼펫이 세워져 있어. · 첼로 **A cello stands in the corner.** / 구석에 첼로가 세워져 있어.
- **조사 흐름**. 오웬 진술 → 의자 아래 니퍼 습득 → 준비실에서 실물 습득 → 현재 소매 촬영 → 이보 진술·단추·니퍼 실물로 심문

### 대회 무대

타라 t4 채점 뒤 이보를 만난다. 추가 사진·소지품은 없다.

- **대화 기록**. 이보 i1·i3·i4로 연습과 시야를 확인하고 핍 p1 뒤 i2로 동시점의 모모 위치를 확인한다.
- **관찰할 소품**. 악보·작은 의자·열린 옆문. 문 너머 사다리·작업등만 보이며 커튼 뒤 바닥은 보이지 않는다. 고친 그림의 무대 위 그랜드 피아노 **A big black piano is on the stage.** / 무대 위에 커다란 검은 피아노가 있어. · 현수막 **There is a long banner over the stage.** / 무대 위에 긴 현수막이 걸려 있어.
- **조사 흐름**. 이보의 시야 → 준비실·핍 조사 → 이보 i2 재확인 → 로비의 타라에게 소지품 보여 주기

### 무대 옆 통로·준비실

타라 t4 채점으로 모모를 만나고, 모모 m2 채점 뒤 핍과 대화한다. 핍 p1 채점 뒤 커튼 조사가 열린다.

| 구분·ID | 이름 | 조사 지점과 열리는 때 | 살펴볼 부분과 쓰임 |
|---|---|---|---|
| 소지품 · violin-case | 검은 바이올린 케이스 | 긴 커튼 뒤 바닥. 핍 p1 채점 뒤 케이스 열기 → 현 네 줄 파손 확인 → 챙기기 | 닫힌 상태에서 검은색·노란 달 스티커, 열린 상태에서 현이 끊어진 바이올린을 살핀다. 바이올린을 담은 케이스 한 개로 소지한다. 타라에게 보여 주고 심문 뒤 돌려준다. |
| 소지품 · gold-button | 민무늬 금색 단추 | 커튼 아래 바닥. 핍 p1 채점 뒤 관찰 → 챙기기 | 금색과 둥근 모양을 살핀다. 습득으로 소매 조사가 열리고, 심문 대질 2에서 실물을 제시한다(정답은 단추뿐, 2026-12-20 사용자 결정). 소유자는 이름표에 적지 않는다. |

- **대화 기록**. 모모 5개·핍 2개 질문. 모모 m5는 니퍼 습득과 파손 관찰 뒤 재방문 질문이다. 현을 끊는 장면을 봤다는 진술은 없다.
- **관찰할 소품**. 사다리·작업등, 커튼 조사 뒤 드러나는 공구함·전구. 이 관찰로 과거 알리바이를 자동 확정하지 않는다. 고친 그림의 게시판 **There are photos and a schedule on the board.** / 게시판에 사진과 일정표가 있어. · 문의 별 **There is a gold star on the door.** / 문에 금색 별이 있어. 옆 통로의 공연 사진 **There are concert photos on the wall.** / 벽에 공연 사진들이 걸려 있어.
- **조사 흐름**. 모모 작업·주변 사람 → 핍 → 커튼 열어 파손 확인 → 케이스·단추 습득 → 이보 i2 → 타라 확인 → 세 후보 의복 비교·모모 대여 진술 → 추리 → 심문. 오웬 o9를 아직 듣지 않았다면 모모의 커튼·운반 후속 질문을 물으러 재방문한다.

### 상세 배경과 클릭 TTS 12개 (사용자 결정)

일반 소품을 누르면 탐정의 짧은 관찰 음성만 들린다. 촬영·증거 노트 저장·받아쓰기·추가 인물 해금은 하지 않는다. 다시 누르면 같은 말을 들을 수 있고, 한국어는 공통 해석 규칙을 따른다. 소품을 모두 눌러야 하는 진행 조건은 없다. 장소별 소품 개수는 게임 화면에 표시하지 않는다.

의자 관찰 hall:f1은 기존 대사를 재사용해 선택 클릭으로 둔다. 입장할 때 자동으로 같은 말을 반복하지 않는다. 공구함과 예비 전구는 핍 p1 채점 뒤 커튼 조사로 드러난 다음 클릭할 수 있다. 습득할 케이스·단추와 일반 소품의 클릭 영역은 겹치지 않게 한다. 소품 음성은 눈앞의 사실만 말하며 물건 주인·범행 시점·과거 인물 위치를 확정하지 않는다.

#### 음악회관 로비

- **인물**: 타라 · 대회 안내판 옆
- **배경 구도**: 따뜻한 나무 벽에 대회 포스터를 붙이고 그 아래 긴 벤치를 둔다. 입구 쪽 작은 탁자에는 대회 프로그램을 쌓아 둔다. 벤치 아래에는 안내지 한 장의 끝이 삐져나와 있다. 타라는 안내판 옆에 서며 탁자와 벤치를 가리지 않는다.

| TTS ID | 클릭 요소 | 영어 / 한국어 | 보이는 시점과 역할 |
|---|---|---|---|
| lobby:poster | 벽의 대회 포스터 | **There is a contest poster on the wall.** / 벽에 대회 포스터가 있어. | 로비 첫 방문부터 |
| lobby:program | 벤치 아래 삐져나온 안내지 | **A contest program under the bench. Someone dropped it.** / 벤치 아래에 대회 안내지가 있네. 누가 떨어뜨렸나 봐. | 로비 첫 방문부터 · 평범한 대회 안내지로 확인 |
| lobby:program-stack | 탁자 위 프로그램 묶음 | **There are programs on the table.** / 탁자 위에 안내지가 있어. | 로비 첫 방문부터 |

#### 출연자 대기실

- **인물**: 오웬 · 통로로 나가는 문 옆
- **배경 구도**: 문 옆에 의자 두 개를 두고 왼쪽 의자 옆 바닥은 비워 둔다. 오른쪽 의자 다리 아래에는 니퍼가 있어 일반 의자 클릭과 겹치지 않는 조사 지점으로 둔다. 맞은편 벽에는 전신거울, 그 옆 작은 탁자에는 물병이 있다. 거울에는 탐정 모자 윗부분이 살짝 비친다. 오웬은 출입문 옆에 서며 빈 케이스 자리와 거울·탁자를 가리지 않는다. 문 너머로 통로 건너 준비실 입구가 보인다.

| TTS ID | 클릭 요소 | 영어 / 한국어 | 보이는 시점과 역할 |
|---|---|---|---|
| hall:f1 | 문 옆 의자 두 개와 빈 바닥 | **There are two chairs next to the door. The case isn't there.** / 문 옆에 의자가 두 개 있어. 케이스는 없네. | 대기실 방문 뒤 · 기존 hall:f1을 의자 클릭에 재사용 |
| waiting:mirror | 벽의 전신거울 | **There is a big mirror on the wall. My hat looks fine.** / 벽에 커다란 거울이 있어. 모자는 잘 쓰고 있어. | 대기실 방문부터 |
| waiting:water | 탁자 위 물병 | **There is a water bottle on the table.** / 탁자 위에 물병이 있어. | 대기실 방문부터 · 소유자는 단정하지 않음 |

#### 대회 무대

- **인물**: 이보 · 무대 가장자리 악보대 옆
- **배경 구도**: 나무 무대 바닥과 객석 일부를 함께 담고, 가장자리에 악보를 펼친 악보대와 작은 의자를 둔다. 이보는 악보대 옆에서 연습한다. 걷힌 검은 옆 가림막(윙) 너머 준비실의 사다리와 작업등이 보이되 커튼 뒤 바닥과 숨긴 케이스는 보이지 않는다.

| TTS ID | 클릭 요소 | 영어 / 한국어 | 보이는 시점과 역할 |
|---|---|---|---|
| stage:sheet-music | 악보대 위 펼친 악보 | **There is sheet music on the stand.** / 악보대에 악보가 있어. | 타라 t4 채점 뒤 무대 방문부터 |
| stage:stool | 악보대 옆 작은 의자 | **There is a stool next to the music stand.** / 악보대 옆에 작은 의자가 있어. | 무대 방문부터 |
| stage:door | 걷힌 옆 가림막 | **The side curtain is open. There is a ladder behind it.** / 옆 가림막이 열려 있어. 그 뒤에 사다리가 있어. | 무대 방문부터 · 현재 시야만 확인, 과거 알리바이는 진술로 판단 |

#### 무대 옆 통로·준비실

- **인물**: 모모 · 사다리 근처 / 핍 · 통로 문가
- **배경 구도**: 통로 문가와 준비실 내부가 한 배경에 보인다. 준비실 입구 가까이에 사다리와 작업등, 안쪽에는 긴 보관용 커튼이 있다. 커튼 뒤 선반 위에는 예비 전구, 선반 아래에는 검은 공구함이 있다. 바닥 케이스와 단추는 기존 단서 자리에 둔다. 모모와 핍은 서로 떨어져 서며 조사 지점을 가리지 않는다.

| TTS ID | 클릭 요소 | 영어 / 한국어 | 보이는 시점과 역할 |
|---|---|---|---|
| backstage:ladder | 사다리와 작업등 | **The ladder is next to the light.** / 사다리가 조명 옆에 있어. | 타라 t4 채점 뒤 준비실 방문부터 |
| backstage:toolbox | 커튼 뒤 선반 아래 검은 공구함 | **A black toolbox under the shelf.** / 선반 아래에 검은 공구함이 있네. | 핍 p1 채점 뒤 커튼 조사로 드러난 다음 |
| backstage:bulbs | 커튼 뒤 선반 위 예비 전구 | **There are spare bulbs on the shelf.** / 선반 위에 예비 전구들이 있어. | 핍 p1 채점 뒤 커튼 조사로 드러난 다음 |

핍 p1 채점 전에 커튼을 누르면 탐정의 짧은 반응만 나온다. 조사 지점의 잠김 반응이라 클릭 TTS 12개에 넣지 않는다.

| ID | 화자 | 영어 / 한국어 |
|---|---|---|
| backstage:curtain-locked | 탐정 | **There is a long curtain here. I should ask more first.** / 긴 커튼이 있네. 먼저 더 물어봐야겠어. |

### 기록과 발견 조건

사진은 sleeve-photo(이보·모모 소매는 선택), 소지품은 tara-photo·violin-case·gold-button·wire-cutters다. 세 소지품을 사진 증거로 중복 생성하지 않는다. 소지품 카드 제목은 보이는 물건 이름만 쓰고, 발견 위치는 관찰 대사로 알게 한다. 소지품 카드와 상세에는 배경 없이 실제 케이스·바이올린, 단추, 니퍼만 보여 준다. 사진 테두리·바닥·커튼 배경은 넣지 않는다. 케이스는 닫힘·열림을 바꿔 끊어진 현과 달 스티커를 다시 확인할 수 있다. 소지품을 다시 열 때의 설명 반복은 학습 횟수에 더하지 않는다.

이름표(2026-11-07 사용자 확정):

| 구분 | 이름표 |
|---|---|
| 장소 | Lobby · Waiting Room · Stage · Backstage |
| 사진 | Owen's sleeves(sleeve-photo) · Ivo's sleeves · Momo's sleeves |
| 소지품 | Black violin case(violin-case) · Gold button(gold-button, 설명 "A small gold button." / 작은 금색 단추야.) · Small cutters(wire-cutters) |
| 소지품 설명 | 케이스는 stage:s2, 단추는 stage:s3, 니퍼는 waiting:c2 대사를 다시 쓴다 |

단추 실물 습득으로 의복 비교가 열린다. 소지품의 단추와 현재 소매 사진을 비교해 은닉을 추궁한다. 현 파손의 범인은 자백 전까지 확정하지 않는다. 케이스를 타라에게 보여 줘도 심문 동안 계속 소지하며, 마지막 건네주기에서만 소지품에서 빠진다. 타라는 파손된 바이올린으로 바로 연주하지 않는다.

### 제작 목록과 공통 동작

질문 21개(타라 6·오웬 4·이보 4·모모 5·핍 2), 사진 1종(소매 선택 2), 소지품 4종(타라 사진 포함), 추리 8문항, 심문 대질 3단계, 선택 클릭 TTS 12개다. 공통 디자인 템플릿 v1을 유지한다. 배경 4곳, 새 인물 5명, 케이스 닫힘·열림과 끊어진 현 네 줄, 단추 실물·현 조각이 날에 남은 니퍼, 현재 소매 사진과 타라 제공 사진, 배경 소품·조사·의뢰·파손 확인·심문·최종 반환 음성이 필요하다. 기획 그림은 참고 구도이며 실제 원화와 녹음은 제작 전이다.

우산의 소지품 카드와 확대 조사·건네주기 흐름을 기준으로 한다. **엔진 추가 필요**: 현장 물건을 사진 촬영 없이 직접 습득하고 현장에서 사라지게 하는 동작, 소지품 케이스의 열기·닫기 확대 조사, 심문에서 소지품 단추와 니퍼를 실물 근거로 내미는 동작. 현재 공통 화면을 유지해 더하며 사건 전용 화면을 만들지 않는다. 점검 결과와 사용자 결정은 [점검 기록](case-04-review.md) 맨 위에 있다. 실제 게임 파일은 기획에서 수정하지 않는다.

### 수정 장면의 그림·음성 제작 항목

| 장면 | 신규로 필요한 것 | 재사용·유지 |
|---|---|---|
| 질문 | 조사 답변 21개 음성, 질문별 보기 | 이보 조사 답변·기존 노트 유지. 실제 녹음은 아직 제작 전 |
| 의복 비교 | 이보 양 소매·모모 양 소매 확대 참고 구도, detective:sleeves-ask·owen/ivo/momo:sleeves·stage:ivo-sleeves·backstage:momo-sleeves 음성 | 오웬 현재 소매·민무늬 금색 단추, 각 인물 기존 장소 |
| 니퍼 조사 | 날에 짧은 조각이 남은 니퍼 원화, detective:take-cutters 음성, 추리 Q6 | 소지품 wire-cutters·violin-case. 추가 사진·별도 현 조각 없음 |
| 조사 연결 | tara:photo-give, detective:think-sleeves·think-cutters, backstage:curtain-locked 음성 | 타라 사진·기존 장소 |
| 심문 시작 | question-thought 음성 | 대기실 배경. 경사 없음(2026-11-17) |
| 심문 | d8·d2·d2-question·d6·d7·오웬 o12·o7과 수정된 해석에 맞는 음성 | 세 대질 구조·기존 이보와 핍 진술·물증 |
| 보고·복습 | 탐정 end1·end-sorry, 타라 end2(감정 sad), 추리 맞장구 8개·오답 반응·단어/예문 음성 | 파손 상태·반환·공통 복습 화면 |

외부 조건으로 잠긴 질문이 있는 방문의 대화 완료와 재방문 해금은 엔진 점검에서 확인했고, 대화 잠금 완화와 단계별 해금을 공통 엔진에 더한다([점검 기록](case-04-review.md) 맨 위). 새 질문이나 조건을 맞추기 위해 사건 전용 화면을 만들지 않는다.

## 11. 실제 발화의 열쇠 표현 점검

예습·질문·노트·해석·오답 재시도 발화는 제외하고 정상 진행에서 반드시 듣는 영어 대사만 센다. 선택 클릭 TTS 12개(hall:f1 포함)는 제외한다. 조명이 다시 켜진다는 came back on의 on, 인사의 Come in, 대회 참여를 뜻하는 in은 위치 표현 횟수에서 제외한다.

| 표현 | 위치 표현으로 듣는 횟수 | 대사 속 쓰임 |
|---|---|---|
| there is | 7회 | 케이스 표식·커튼 뒤 케이스·현장 단추·현재 소매·의자 아래 니퍼·날의 현 조각 |
| there are | 3회 | 타라가 설명한 의자·예비 전구들·끊어진 현 |
| in | 6회 | 케이스 안·대기실·추리 맞장구의 사진 속 표식 |
| on | 14회 | 달 스티커·소매 단추·무대·사다리·전구 선반·니퍼 날의 현 조각·추리 맞장구 |
| under | 5회 | 이미 찾아본 의자 아래·선반 아래 공구함·커튼 아래 단추와 그 추궁·오른쪽 의자 아래 니퍼 |
| next to | 10회 | 케이스의 마지막 자리·오웬의 주장과 탐정의 반박·이보의 시야와 모모의 작업 위치 |
| behind | 8회 | 오웬이 본 공구함 운반·모모의 전구 보관 장소·핍의 목격·발견과 추궁·타라에게 한 보고 |

**다음 단계**는 장면별 그림 계획을 사용자와 정하고(비용 안내 뒤 생성) 엔진·데이터를 개발한 뒤 녹음하는 것이다. 질문별 보기·추리 보기·반응·힌트와 예습·복습은 12–13절까지 작성했다. 이보의 추가 위치 확인은 사용자 결정으로 넣지 않는다. 실제 음성 청취·학생 플레이·최종 원화의 시야와 단추 식별성은 검증 전이다. 설계서와 다른 개발 축약은 하지 않는다.


## 12. 받아쓰기 보기와 균형

질문 21개는 유지한다. 이보의 기존 질문·답변·노트 빈칸·위치 진술은 그대로 둔다(사용자 결정). 다른 답변은 짧게 다듬고 빈칸은 단서·열쇠 표현을 중심으로 줄였다. 아래 같은 낱말이 두 번 나오면 별도 카드 두 개이며, 빈칸은 실제 대답과 정확히 같다. There is/are가 들리는 타라 t2·t3, 모모 m3에는 그 부분도 빈칸이다(사용자 결정 2026-11-09: 열쇠 표현을 직접 받아 적게, 보기에 There is · There are · They are). 보기는 질문마다 오답 4개 이상이다(사용자 요청: 선택지를 더 많이. 소리가 비슷한 말이나 같은 종류의 말, 타라 t4는 범인 동물을 정할 때 함께 정한다).

| 질문 ID | 보기 카드 |
|---|---|
| `tara:t0` | missing · find · broken · leave · mixing · fine |
| `tara:t5` | rehearsal · lobby · contest · stage · hobby · library |
| `tara:t1` | in · next to · waiting room · on · behind · lobby · under |
| `tara:t2` | There is · yellow moon · on · There are · They are · yellow star · under · yellow spoon · in |
| `tara:t4` | dog · goat · mole · deer · bear · rabbit · fox |
| `owen:o1` | next to · whole time · behind · last time · under · whole day |
| `owen:o8` | turn · tool · train · tune · time · town |
| `owen:o2` | lobby · ladder · library · hobby · lady · hallway |
| `owen:o9` | black toolbox · behind · black case · next to · black box · under |
| `ivo:i1` | next to · music stand · on · stage · behind · toolbox · under · lobby |
| `ivo:i3` | practice · last part · protect · first part · play · fast part |
| `ivo:i4` | side curtain · open · ladder · next to · floor · closed · mirror · behind |
| `ivo:i2` | on · ladder · next to · stage · on · under · chair · behind · lobby |
| `momo:m1` | fixed · next to · found · behind · mixed · under |
| `momo:m3` | There are · bulbs · behind · There is · They are · buttons · next to · bells · under |
| `momo:m4` | black toolbox · under · black case · on · black box · behind |
| `momo:m2` | Pip · light · Ivo · night · Tara · right |
| `momo:m5` | lent · Owen · left · Ivo · sent · Tara |
| `pip:p1` | black case · behind · black toolbox · next to · black bag · under |
| `pip:p2` | door · couldn't · floor · could · window · didn't · wall |



### 수정 후 실제 균형

| 항목 | 수정 전 | 수정 후 |
|---|---:|---:|
| 받아쓰기 질문 | 21 | 21 |
| 빈칸 | 78 | 50 |
| 평균 답변 단어 | 14.4 | 12.4 |
| 최장 답변 단어 | 22 | 18 (타라 t4) |
| 질문당 빈칸 범위 | 2–6 | 1–5 |
| 3칸 초과 문항 | 10 | 3 (이보 i1·i4·i2 유지) |
| 타라 / 오웬 / 이보 / 모모 / 핍 빈칸 | 27 / 12 / 15 / 18 / 6 | 13 / 6 / 15 / 10 / 3 |
| 가장 높은 인물 빈칸 비중 | 34.6% | 31.9% (이보) |
| 3문장 답변 | 5 | 1 |

질문 수와 전체 빈칸은 제안 기준(12–15문항·30–38칸)보다 많다. 질문을 늘려 달라는 사용자 요청과 이번 이보 유지 결정을 반영한 범위이며, 실제 듣기 부담은 학생 검증 전이다. 사진 1종·소지품 4종·추리 8문항·대질 3단계·선택 소품 TTS 12개는 유지한다.

## 13. 예습·복습

### 열쇠 표현: 사건 밖 예문

한국어는 해석을 눌렀을 때만 보인다. 핵심 의미 대조는 **next to / behind**이며 there is/are와 in/on/under는 앞 사건에서 배운 표현을 다시 쓴다.

| 표현 | 한국어 설명 | 사건 밖 예문 3개 |
|---|---|---|
| there is | 하나인 물건이 어디에 있는지 말한다. | There is a cup on the table. / 탁자 위에 컵 하나가 있어.<br>There is a box in the room. / 방 안에 상자 하나가 있어.<br>There is a ball under the desk. / 책상 아래에 공 하나가 있어. |
| there are | 둘 이상인 물건이 어디에 있는지 말한다. | There are two books on the desk. / 책상 위에 책 두 권이 있어.<br>There are three cups in the box. / 상자 안에 컵 세 개가 있어.<br>There are shoes under the bed. / 침대 아래에 신발이 있어. |
| in | 안쪽 공간에 들어 있는 위치를 나타낸다. | The pencil is in the bag. / 연필은 가방 안에 있어.<br>The milk is in the fridge. / 우유는 냉장고 안에 있어.<br>There is a toy in the box. / 상자 안에 장난감이 있어. |
| on | 물건이 표면에 닿아 있는 위치를 나타낸다. 사다리·무대 위에도 쓴다. | The pencil is on the bag. / 연필은 가방 위에 있어.<br>A book is on the shelf. / 책이 선반 위에 있어.<br>There is a picture on the wall. / 벽에 그림이 있어. |
| under | 다른 물건 아래쪽의 위치를 나타낸다. | The ball is under the chair. / 공은 의자 아래에 있어.<br>My shoes are under the bed. / 내 신발은 침대 아래에 있어.<br>A box is under the table. / 상자는 탁자 아래에 있어. |
| next to | 바로 옆에 있는 위치를 나타낸다. | The lamp is next to the bed. / 램프는 침대 옆에 있어.<br>My bag is next to the chair. / 내 가방은 의자 옆에 있어.<br>The cup is next to the plate. / 컵은 접시 옆에 있어. |
| behind | 다른 물건 뒤에 가려진 위치를 나타낸다. | The cat is behind the door. / 고양이는 문 뒤에 있어.<br>A box is behind the sofa. / 상자는 소파 뒤에 있어.<br>The tree is behind the house. / 나무는 집 뒤에 있어. |

### 복습 사건 요약

해결 뒤 복습의 사건 요약 문구다(2026-11-07 사용자 확정).

> 음악 대회를 앞두고 타라의 바이올린 케이스가 사라졌다. 케이스는 준비실 커튼 뒤에 있었고, 바이올린의 현은 모두 끊어져 있었다. 범인은 대회에서 이기고 싶었던 오웬. 커튼 아래 단추와 소매, 모모에게 빌린 니퍼로 드러났다.

### 복습 단어와 표현

단어 뜻은 사건 해결 후 복습에서 기본 표시한다. 인물 이름은 단어 목록에서 뺀다. 아래 단어는 실제 빈칸에서 고르고, 추가 표현은 근거 대사와 함께 별도로 적는다. 위치의 on과 come back on의 on을 같은 문법으로 설명하지 않는다.

| 단어 | 뜻 | 빈칸 출처 |
|---|---|---|
| missing | 없어진 | 타라 t0 |
| find | 찾다 | 타라 t0 |
| rehearsal | 리허설 | 타라 t5 |
| lobby | 로비 | 타라 t5·오웬 o2 |
| waiting room | 대기실 | 타라 t1 |
| yellow moon | 노란 달 | 타라 t2 |
| dog | 개, 강아지 | 타라 t4 |
| goat | 염소 | 타라 t4 |
| mole | 두더지 | 타라 t4 |
| turn | 차례 | 오웬 o8 |
| black toolbox | 검은 공구함 | 오웬 o9·모모 m4 |
| music stand | 악보대 | 이보 i1 |
| stage | 무대 | 이보 i1·i2 |
| practice | 연습하다 | 이보 i3 |
| last part | 마지막 부분 | 이보 i3 |
| door | 문 | 핍 p2 |
| side curtain | (무대) 옆 가림막 | 이보 i4 |
| open | 열린 | 이보 i4 |
| ladder | 사다리 | 이보 i4·i2 |
| fixed | 고쳤다, fix의 과거형 | 모모 m1 |
| bulbs | 전구들 | 모모 m3 |
| light | 조명 | 모모 m2 |
| lent | 빌려줬다, lend의 과거형 | 모모 m5 |
| black case | 검은 케이스 | 핍 p1 |

| 표현 | 뜻 | 근거 대사 |
|---|---|---|
| the whole time | 내내, 줄곧 | 오웬 o1 · I stayed next to the door the whole time. |
| come back | 돌아오다 | 타라 t5 · when I came back from the lobby |
| go out | 불이 꺼지다 | 모모 m1 · It went out after rehearsal. |
| come back on | 불이 다시 켜지다 | 핍 p1·이보 i2 · when the light came back on |

### 들은 표현과 추리의 연결

| 들은 말 | 가능한 판단 |
|---|---|
| 타라 t1의 in / next to | 케이스 안에 보관한 악기와 케이스를 둔 의자 옆을 구별한다. |
| 오웬 o1의 next to, o9의 behind | 문 옆에 머물렀다는 주장과 커튼 뒤 출입을 비교한다. |
| 모모 m3·m4의 on / under / behind | 예비 전구·공구함 위치와 커튼 출입 이유를 구별한다. |
| 핍 p1의 behind, 이보 i2의 on | 같은 조명 시점에 케이스와 모모가 다른 곳에 있었음을 판단한다. |
| hall:f4의 on과 missing | 소매에 남은 단추와 빠진 자리를 실물과 비교한다. |
| 모모 m5의 lent | 도구 대여 진술을 기록하고 심문에서 오웬의 인정을 확인한다. |
