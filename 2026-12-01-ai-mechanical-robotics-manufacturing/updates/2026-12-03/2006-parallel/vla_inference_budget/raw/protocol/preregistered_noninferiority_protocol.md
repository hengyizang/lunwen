# 독립 evaluation block 및 5 pp 비열등성 사전등록 계획 (2026-08-11)

## 결정과 현재 상태

SmolVLA와 π0.5의 기존 400-episode 결과는 task와 initial condition을 구성 간 짝지은 한 번의 deterministic 평가 블록이다. 새 실험은 기존 데이터를 확증 자료로 재사용하지 않고, **서로 겹치지 않는 두 개의 새 initial-state block**에서 각 base/variant를 같은 seed와 상태로 짝지어 반복한다. 비열등성 한계는 결과를 보기 전에 variant−base **−5 percentage points (pp)**로 고정한다.

기계 판독 가능한 동결 명세는 `configs/preregistered_libero_multiseed_5pp_ni.json`이다. GPU-free 설계·검증과 SmolVLA/π0.5 B1/B2 수집 및 동결 분석을 모두 완료했다.

## 실행 현황 (2026-08-12)

- SmolVLA B1/B2: **완료**, 24 cells, 총 2,400 episodes. 모든 cell이 100-entry seed/state mapping과 결과 completeness audit를 통과했다.
- SmolVLA $S=3$ vs. base: base 61.25%, variant 66.75%, $\Delta=+5.50$ pp, Bonferroni 조정 단측 하한 $+1.875$ pp, **5-pp NI PASS**.
- SmolVLA joint $S=4,K=10$ vs. base: base 61.25%, variant 64.125%, $\Delta=+2.875$ pp, 조정 하한 $-1.875$ pp, **5-pp NI PASS**.
- π0.5 B1/B2: **완료**, 총 1,600 episodes. Base 89.25%, variant 89.375%, $\Delta=+0.125$ pp, 조정 단측 하한 $-2.625$ pp, **5-pp NI PASS**. Block delta는 $+0.75/-0.50$ pp(평균 $+0.125\pm0.884$ pp)다.
- 전체 family: **PASS**. 사전등록한 세 co-primary 비교가 모두 조정 단측 하한 $>-5$ pp 조건을 만족했다.

최종 분석 산출물은 `reports/smolvla/preregistered_5pp_ni_results.{md,json}`이며 `analysis_status=complete`이다.

## 연구 질문과 가설

세 개의 co-primary 비교를 평가한다.

1. SmolVLA `S=3,K=1` 대 stock `S=10,K=1`.
2. SmolVLA joint `S=4,K=10` 대 stock `S=10,K=1`.
3. π0.5 `S=1 + automatic masked-prefix elimination` 대 stock `S=10`.

각 비교에서 효과는 전체 LIBERO 성공률의 `variant − base`이다. 귀무가설은 `delta <= −5 pp`, 대립가설은 `delta > −5 pp`이다. 이는 등가성 검정이 아니며, +5 pp 상한을 요구하지 않는다.

## 평가 단위와 독립 반복

각 block은 LIBERO-Spatial, Object, Goal, Long의 각 10개 task와 task당 10 episode, 즉 구성당 400 episode이다.

| 구분 | initial-state index | evaluation start seed | 분석 역할 |
|---|---:|---:|---|
| legacy | 0–9 | 1000(default) | power planning 및 보조 결과만 사용 |
| confirmatory B1 | 10–19 | 11000 | 확증 분석 |
| confirmatory B2 | 20–29 | 21000 | 확증 분석 |

LeRobot의 top-level `--seed`는 simulator RNG를 설정하지만 저장된 LIBERO initial-state 선택을 바꾸지 않는다. 기존 구현은 batch size 1에서 상태 0부터 차례로 사용하므로 seed만 바꾼 반복은 같은 initial state 0–9를 재사용한다. 또한 성공 종료 시 환경이 내부 `reset(seed=None)`을 수행하여 다음 state counter를 한 번 더 진행시키므로, offset만 주어도 다음 상태가 이전 policy 결과에 의존할 수 있다. 실행 wrapper는 매 명시적 episode reset에서 `state index = block offset + (episode seed − block start seed)`를 다시 설정한다. 따라서 B1/B2의 base와 모든 대응 variant는 이전 성공 여부와 무관하게 suite/task/initial-state index/seed가 완전히 같으며, 실제 매핑은 각 cell의 `run.log`에 기록된다.

실행 전에 `scripts/check_libero_initial_state_blocks.py`가 40개 task 모두에서 state 0–29의 존재와 hash 유일성을 확인한다. 이 검증 실패 시 GPU 평가는 시작하지 않는다.

## 표본수와 GPU-free power 진단

확증 자료는 비교당 `2 blocks × 40 tasks × 10 episodes = 800 paired episodes`와 80개의 task-block cluster이다. 기존 block의 paired task effect를 재표집하는 설계 민감도 분석은 `scripts/plan_preregistered_multiseed_power.py`로 실행하며, 산출물은 `reports/smolvla/preregistered_multiseed_power_plan.{md,json}`에 저장한다.

이 simulation은 legacy 데이터와 task-block exchangeability에 의존하는 근사치이며 확증 검정이 아니다. 새 자료의 효과가 기존과 다를 수 있으므로 power 값으로 표본수를 사후 변경하지 않는다. B1/B2를 모두 끝내며 결과 기반 조기 중단은 허용하지 않는다.

동결 전 실행한 50,000회 planning simulation에서 두 새 block의 비열등성 통과 확률은 legacy delta가 반복될 때 S3 99.3%, joint 94.9%, π0.5 90.7%였다. 실제 delta가 0 pp인 보수적 시나리오에서는 각각 78.7%, 51.8%, 93.3%로, 특히 joint 비교가 기존의 양의 delta에 의존한다는 위험을 드러낸다. 이는 숨기지 않고 결과 해석의 제한으로 유지하며, 결과를 본 뒤 block을 추가하지 않는다.

## 사전 고정 분석

- Primary endpoint: 4-suite 전체의 episode-level binary success.
- Estimand: 두 새 block에 대한 paired success difference, variant−base(pp).
- Primary interval: block별 층화를 유지하면서 task를 cluster 단위로 재표집하는 paired bootstrap. 세 co-primary 비교의 family-wise one-sided alpha 0.05를 위해 각 비교에 Bonferroni `alpha=0.05/3`, 즉 one-sided 98.333% lower bound를 적용한다.
- 성공 기준: 각 비교의 조정 lower bound가 **엄격히 −5 pp보다 클 때** 그 비교를 비열등으로 판정한다. 세 비교 모두 통과해야 전체 co-primary 결론을 통과로 표시한다.
- 필수 보조 보고: B1/B2별 base, variant, paired delta; 두 block delta의 mean ± sample std(단, n=2로 불안정함을 명시); legacy를 포함한 3-block 그림은 supportive only; unadjusted one-sided 95% lower bound; paired discordance와 exact McNemar; suite별 결과.
- 강건성 분석: B1-only/B2-only 결과, task-level leave-one-out, missing episode를 failure로 둔 분석.
- 해석 범위: 두 사전 지정 block에서의 비열등성이다. 두 새 block만으로 모든 가능한 evaluation seed에 대한 random-effects 일반화를 주장하지 않는다.

## 실패, 재실행, 제외 규칙

- policy가 첫 제어 action을 낸 뒤 발생한 timeout, simulator failure, NaN, 또는 누락 episode는 failure로 센다.
- policy control 전에 명확히 기록된 infrastructure failure(container/EGL/checkpoint load failure)만 재실행할 수 있다. 이 경우 동일 suite/task/state/seed의 base와 variant 쌍을 모두 재실행한다.
- 성능 결과를 본 뒤 episode, task, suite, 또는 block을 제외하지 않는다.
- 중간 성공률을 사용한 peeking, 표본수 변경, 선택적 중지, margin 변경을 금지한다.
- 기존 state 0–9 결과는 확증 표본에 합치지 않는다.

## 실행 순서와 시간 편향 억제

SmolVLA를 먼저 실행하고 π0.5를 다음에 실행한다. B1의 구성 순서는 base→S3→joint 및 base→π0.5 variant이고, B2는 joint→S3→base 및 π0.5 variant→base로 뒤집는다. 각 block 안에서 suite 순서는 spatial→object→goal→long으로 고정한다. 모든 cell은 batch size 1, task 순차 실행, 동일 checkpoint와 harness를 사용한다.

총 추가량은 SmolVLA 2,400 episodes와 π0.5 1,600 episodes, 합계 4,000 episodes이다. 기존 SmolVLA 실행시간을 기준으로 SmolVLA 부분은 약 22 GPU-hour로 예상한다. π0.5는 첫 완료 cell의 실제 `eval_ep_s`로 잔여 시간을 갱신하되 표본수나 분석법은 바꾸지 않는다.

## 실행 및 대기 절차

GPU가 없는 단계에서 다음을 완료한다.

1. protocol JSON과 본 문서를 동결한다.
2. seed와 initial-state offset을 분리 제어하는 wrapper를 구현하고 정적 검사한다.
3. legacy paired 자료로 power/design sensitivity를 생성한다.
4. checkpoint/config 존재, 40 task의 state 0–29 존재·유일성, output collision을 확인한다.
5. `scripts/run_preregistered_multiseed_eval.sh`의 dry-run 명령을 저장·검토한다.

검증 결과 40개 task 모두에 50개의 저장 initial state가 있었고, 각 task의 index 0–29 hash는 모두 고유했다. 따라서 legacy(0–9), B1(10–19), B2(20–29)는 실제 파일 수준에서 겹치지 않는다. 두 checkpoint config, JSON/schema, Python 문법, shell 문법과 40개 cell dry-run도 통과했다.

GPU 단계는 기존 GPU 작업이 종료될 때까지 시작하지 않는다. launcher는 기본적으로 dry-run만 하며 실제 실행에는 명시적으로 `RUN_CONFIRMATORY=yes`가 필요하다. GPU가 비면 먼저 `FAMILY=smolvla BLOCKS=b1`로 시작하고, 완료 및 completeness audit 후 B2, 이어서 π0.5 B1/B2 순으로 진행한다.

## 예정 산출물

- Protocol: `configs/preregistered_libero_multiseed_5pp_ni.json`
- Initial-state audit: `reports/smolvla/preregistered_initial_state_preflight.json`
- Planning power: `reports/smolvla/preregistered_multiseed_power_plan.{md,json}`
- Raw results: `outputs/libero_eval/preregistered_5pp_ni/{smolvla,pi05}/{b1,b2}/...`
- Confirmatory analysis: `reports/smolvla/preregistered_5pp_ni_results.{md,json}`

논문 본문에는 B1/B2가 모두 끝나고 동결 분석이 완료되기 전까지 새 multi-seed 또는 confirmatory 5 pp 비열등성 주장을 추가하지 않는다.

---

## Amendment 3 — task-identity clustered bootstrap sensitivity analysis

**Declared 2026-09-16, before the analysis was run.**

The confirmatory analysis prespecified in this protocol resamples the 80 task-block clusters. A
reviewer may object that the same 40 task identities appear in both confirmation blocks, so those
80 clusters are not mutually independent. We will therefore run a **sensitivity analysis** that
resamples the **40 task identities** instead, carrying both blocks and all paired episodes of a
selected identity together, with 100,000 resamples and the same one-sided Bonferroni level
0.05/3.

**Status of the two analyses.** The 80-cluster analysis prespecified above remains the **primary**
confirmatory analysis. The task-identity analysis is a declared sensitivity check. It does not
replace the primary analysis and is not used to redefine any co-primary outcome.

**Reporting rule, fixed in advance.** Halving the number of resampling units is expected to widen
every interval, so a co-primary that passes under the primary analysis may fail under this one.
Whatever the outcome:

1. Both sets of adjusted one-sided lower bounds are reported, for all three co-primary
   comparisons, whether they agree or not.
2. If any co-primary's adjusted lower bound crosses −5 pp under task-identity clustering, that
   fact is stated in the Results and the corresponding claim is qualified in the Abstract and
   Limitations. The primary result is not withdrawn, because it remains valid on its own
   prespecified terms, but it is no longer presented without the qualification.
3. Neither analysis is selected after the fact on the basis of which gives the more favourable
   answer.
