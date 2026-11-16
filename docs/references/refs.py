"""레퍼런스 목록. (제목, 주소, 메모) - 메모는 검색 결과·페이지 제목·본문 확인으로 뒷받침되는 내용만 적는다."""

AX = "https://arxiv.org/abs/"
GH = "https://github.com/"
HF = "https://huggingface.co/"

SECTIONS = [
    (
        "표준과 위협 분류",
        "발표와 문서에서 근거로 댈 공식 자료",
        [
            (
                "OWASP LLM01:2025 Prompt Injection",
                "https://genai.owasp.org/llmrisk/llm01-prompt-injection/",
                "LLM 10대 위험 1위 항목의 공식 정의와 완화책. 가장 먼저 인용할 자료",
            ),
            (
                "OWASP LLM Prompt Injection Prevention Cheat Sheet",
                "https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html",
                "구현자용 방어 점검표. 우리 규칙·출력 검사와 항목별로 대조해 볼 것",
            ),
            (
                "NIST AI 600-1 Generative AI Profile (PDF)",
                "https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf",
                "AI RMF의 생성형 AI 프로파일. 신청서에 쓴 NIST AI RMF의 해당 문서",
            ),
            (
                "NIST AI Risk Management Framework",
                "https://www.nist.gov/itl/ai-risk-management-framework",
                "프레임워크 본 페이지",
            ),
            (
                "MITRE ATLAS",
                "https://atlas.mitre.org/",
                "AI 공격 기법 분류 체계. 프롬프트 인젝션은 AML.T0051",
            ),
            (
                "NCSC - Prompt injection is not SQL injection",
                "https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection",
                "영국 국가사이버보안센터. LLM은 지시와 데이터 사이에 보안 경계가 없어 완전 차단이 어렵다는 설명",
            ),
        ],
    ),
    (
        "국내 제도와 가이드",
        "공공·금융 진입을 말할 때 필요한 자료",
        [
            (
                "국정원 N2SF 보안가이드라인 1.0 발표",
                "https://byline.network/2025/09/9-345/",
                "바이라인네트워크, 2025. 9. 생성형 AI 활용이 정보서비스 모델에 포함",
            ),
            (
                "2026년 국가 망 보안체계 도입 지원사업",
                "https://www.gttkorea.com/news/articleView.html?idxno=26060",
                "GTT코리아, 2026. 6. 17. 총 45억 원, 수요기관 6곳. 본문 확인",
            ),
            (
                "개인정보위 - 생성형 AI 개발·활용을 위한 개인정보 처리 안내서",
                "https://www.privacy.go.kr/front/bbs/bbsView.do?bbsNo=BBSMSTR_000000000049&bbscttNo=20836",
                "개인정보 포털 게시글, 2025. 8. 안내서 원문 내려받기",
            ),
            (
                "KISA - 인공지능(AI) 보안 안내서",
                "https://www.kisa.or.kr/2060204/form?lang_type=KO&page=&postSeq=19",
                "개발자·서비스 제공자용 점검 항목",
            ),
            (
                "국정원 - 챗GPT 등 생성형 AI 활용 보안 가이드라인",
                "https://www.etnews.com/20230629000228",
                "전자신문 보도, 2023. 6. 29. 민감정보 입력 금지 등 수칙",
            ),
            (
                "정부 AI 보안 가이드라인 정리 (법무법인 화우)",
                "https://www.lawtimes.co.kr/news/articleView.html?idxno=215854",
                "법률신문 기고. 여러 가이드라인을 한 번에 훑을 때",
            ),
        ],
    ),
    (
        "논문 - 공격과 평가",
        "arXiv 페이지에서 제목을 대조했다. 본문은 읽지 않았다",
        [
            (
                "Ignore Previous Prompt: Attack Techniques For Language Models",
                AX + "2211.09527",
                "Perez, Ribeiro, 2022. 지시 무력화 공격의 출발점. 초록 확인",
            ),
            (
                "Not what you've signed up for (간접 프롬프트 인젝션)",
                AX + "2302.12173",
                "Greshake 외, 2023. 외부 콘텐츠를 통한 공격. 초록 확인",
            ),
            (
                "Formalizing and Benchmarking Prompt Injection Attacks and Defenses",
                AX + "2310.12815",
                "Liu 외, USENIX Security 2024. 공격 5종, 방어 10종 비교. 초록 확인",
            ),
            (
                '"Do Anything Now": In-The-Wild Jailbreak Prompts',
                AX + "2308.03825",
                "실제 유포된 탈옥 프롬프트의 특성 분석",
            ),
            (
                "Universal and Transferable Adversarial Attacks on Aligned Language Models",
                AX + "2307.15043",
                "자동으로 만든 공격 문자열이 여러 모델에 통한다는 연구",
            ),
            (
                "Tensor Trust: Interpretable Prompt Injection Attacks from an Online Game",
                AX + "2311.01011",
                "온라인 게임에서 사람이 만든 공격을 모은 데이터",
            ),
            (
                "Ignore This Title and HackAPrompt",
                AX + "2311.16119",
                "세계 규모 프롬프트 해킹 대회로 모은 공격",
            ),
            (
                "Benchmarking and Defending Against Indirect Prompt Injection Attacks",
                AX + "2312.14197",
                "간접 인젝션 벤치마크",
            ),
            (
                "AgentDojo",
                AX + "2406.13352",
                "도구를 쓰는 에이전트의 인젝션 공격·방어 평가 환경",
            ),
            ("JailbreakBench", AX + "2404.01318", "탈옥 견고성 공개 벤치마크"),
            (
                "Gandalf the Red: Adaptive Security for LLMs",
                AX + "2501.07927",
                "Lakera의 Gandalf 게임 데이터 기반 연구",
            ),
            (
                "The Attacker Moves Second",
                AX + "2510.09023",
                "Nasr 외, 2025. 방어 12종을 대부분 90% 넘게 우회. 초록 확인",
            ),
            (
                "Adversarial Prompt Evaluation",
                AX + "2502.15427",
                "가드레일 여러 종을 프롬프트 공격으로 체계적으로 비교",
            ),
        ],
    ),
    (
        "논문 - 방어와 가드레일",
        "우리 구조의 각 부분에 대응하는 연구",
        [
            (
                "InjecGuard: Over-defense in Prompt Injection Guardrail Models",
                AX + "2410.22770",
                "Li 외, 2024. 공격 단어가 든 정상 문장 339건(NotInject)으로 오탐 측정. 초록 확인",
            ),
            (
                "Llama Guard",
                AX + "2312.06674",
                "Inan 외, 2023. 입력과 응답을 모두 분류하는 안전 모델. 초록 확인",
            ),
            (
                "LlamaFirewall",
                AX + "2505.03574",
                "Chennabasappa 외, 2025. PromptGuard 2와 맞춤 검사기를 묶은 오픈소스 가드레일. 초록 확인",
            ),
            (
                "NeMo Guardrails",
                AX + "2310.10501",
                "프로그래밍 가능한 레일로 LLM 응용을 통제하는 툴킷",
            ),
            (
                "Defending Against Indirect Prompt Injection Attacks With Spotlighting",
                AX + "2403.14720",
                "신뢰할 수 없는 입력을 표시해 지시와 구분하는 방법. Microsoft가 실서비스 방어로 소개",
            ),
            (
                "StruQ: Structured Queries",
                AX + "2402.06363",
                "지시와 데이터를 구조적으로 나눠 넣는 방어",
            ),
            (
                "Defeating Prompt Injections by Design (CaMeL)",
                AX + "2503.18813",
                "탐지 대신 설계로 막는 접근",
            ),
            (
                "Design Patterns for Securing LLM Agents against Prompt Injections",
                AX + "2506.08837",
                "에이전트 보안 설계 패턴 여섯 가지. Simon Willison 해설 글과 함께 볼 것",
            ),
            (
                "Defending Against Prompt Injection With a Few DefensiveTokens",
                AX + "2507.07974",
                "소수의 방어용 토큰으로 막는 방법",
            ),
            (
                "Protect: Guardrailing Stack for Enterprise LLM Systems",
                AX + "2510.13351",
                "기업용 가드레일 스택. 설명 가능성과 지연 문제를 다룸",
            ),
            (
                "Hide and Seek (HaS)",
                AX + "2309.03057",
                "Chen 외, 2023. 개인정보를 가려 보내고 응답에서 되돌림. 우리 마스킹과 같은 구조. 초록 확인",
            ),
            (
                "PAPILLON",
                AX + "2410.17127",
                "로컬 모델과 외부 모델을 섞어 개인정보를 지키는 방법",
            ),
            (
                "FENCE",
                AX + "2602.18154",
                "Kim 외, 2026. 한국어-영어 금융 분야 멀티모달 탈옥 탐지 데이터셋. 초록 확인",
            ),
        ],
    ),
    (
        "논문 - 프롬프트 유출과 문맥 유출",
        "우리 연구 주제의 선행 연구. 2026. 10. 7. 추가 확인",
        [
            (
                "Inadvertent Context Leakage in Language Models",
                AX + "2608.19857",
                "Fairoze 외, 2026. 8. 공격이 아닌 평범한 요청의 응답에서도 문맥 속 비밀이 복원된다. 성능 좋은 모델일수록 더 샌다. 우리 관찰과 가장 가까움. 초록 확인",
            ),
            (
                "Evaluation of Prompt Injection Defenses in Large Language Models",
                AX + "2604.23887",
                "Deep 외, 2026. 4. 2만 건 넘는 적응형 공격에서 모델에 맡긴 방어는 모두 뚫렸고, 응용 코드의 출력 필터만 유출 0건. 우리 구조의 근거. 초록 확인",
            ),
            (
                "Can You Keep a Secret? Involuntary Information Leakage in Language Model Writing",
                AX + "2605.10794",
                "Holtzman, West, 2026. 5. 비밀 단어가 글자로는 안 나와도 주제와 소재로 새어 나온다. 글자 일치 검사의 한계. 초록 확인",
            ),
            (
                "Can LLMs Keep a Secret? (ConfAIde)",
                AX + "2310.17884",
                "Mireshghallah 외, ICLR 2024. 사람이라면 말하지 않을 상황에서 GPT-4가 39% 비율로 사적 정보를 드러냄. 초록 확인",
            ),
            (
                "CAPTURE: Context-Aware Prompt Injection Testing",
                AX + "2505.12368",
                "Kholkar, Ahuja, ACL LLMSec 2025. 탐지 모델들이 문맥을 고려한 상황에서 놓침과 오탐이 모두 높다. 초록 확인",
            ),
            (
                "The Model's Tell: Measuring Context-Leakage Attack Signals",
                AX + "2608.17829",
                "Zhang 외, 2026. 8. 시스템 프롬프트·검색 문서 유출 시도를 모델의 토큰 확률로 탐지. 11종 LLM. 초록 확인",
            ),
            (
                "Effective Prompt Extraction from Language Models",
                AX + "2307.06865",
                "Zhang, Carlini, Ippolito, 2023. 단순한 글 공격만으로 시스템 프롬프트가 높은 확률로 추출됨. 11종 LLM. 초록 확인",
            ),
            (
                "Raccoon: Prompt Extraction Benchmark",
                AX + "2406.06737",
                "Wang 외, ACL 2024 Findings. 추출 공격 14종과 방어 템플릿을 묶은 벤치마크. 초록 확인",
            ),
            (
                "Prompt Leakage effect and defense strategies for multi-turn LLM interactions",
                AX + "2404.16251",
                "Agarwal 외, Salesforce. 여러 턴 공격으로 성공률 17.7%에서 86.2%. 방어 7종 비교. 초록 확인",
            ),
            (
                "System Prompt Extraction Attacks and Defenses in LLMs (SPE-LLM)",
                AX + "2505.23817",
                "Das 외, 2025. 추출 공격과 방어 3종을 묶은 평가 틀. 초록 확인",
            ),
            (
                "PLeak: Prompt Leaking Attacks",
                AX + "2405.06823",
                "프롬프트 유출 공격을 자동으로 만드는 방법",
            ),
            (
                "Why Are My Prompts Leaked?",
                AX + "2408.02416",
                "프롬프트가 새는 원리 분석과 방어",
            ),
            ("PromptKeeper", AX + "2412.13426", "시스템 프롬프트 보호 방법"),
            (
                "ProxyPrompt",
                AX + "2505.11459",
                "원래 프롬프트를 대리 프롬프트로 바꿔 추출을 막는 방법",
            ),
            (
                "Multi-Stage Prompt Inference Attacks on Enterprise LLM Systems",
                AX + "2507.15613",
                "기업용 LLM 시스템 대상의 다단계 추론 공격",
            ),
            (
                "Bypassing Prompt Guards in Production with Controlled-Release Prompting",
                AX + "2510.01529",
                "실서비스 프롬프트 가드를 우회하는 방법",
            ),
            (
                "Prompt Overflow: What the Guardrail Inspects Is Not What the Model Infers",
                AX + "2605.23196",
                "가드레일이 보는 범위와 모델이 읽는 범위의 차이를 이용한 공격",
            ),
            (
                "OWASP LLM07:2025 System Prompt Leakage",
                "https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/",
                "시스템 프롬프트는 비밀로 취급하면 안 되고 민감 정보를 넣지 말라는 공식 입장. 우리 시연 시나리오를 바꿔야 하는 이유. 본문 확인",
            ),
            (
                "한국어 악성 프롬프트 주입 공격을 통한 거대 언어 모델의 유해 표현 유도",
                "https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003089525",
                "정보보호학회논문지 34권 3호, 2024. 한국어 프롬프트 주입 연구. 유해 표현이 주제이고 기밀 유출은 아님",
            ),
            (
                "salesforce/prompt-leakage (GitHub)",
                GH + "salesforce/prompt-leakage",
                "Salesforce 논문의 코드와 데이터",
            ),
        ],
    ),
    (
        "논문 - 여러 턴 탐지와 스트리밍 검사",
        "대화를 순서대로 보는 탐지. 이후 계획의 선행 연구. 2026. 10. 14. 초록 확인, 본문은 읽지 않았다",
        [
            (
                "Peak + Accumulation: A Proxy-Level Scoring Formula for Multi-Turn LLM Attack Detection",
                AX + "2602.11247",
                "Corll, 2026. 2. 프록시 단계에서 턴별 점수를 대화 단위 위험 점수로 합치는 공식. CUSUM에서 착안. 대화 10,654건에서 재현율 90.8%, 오탐 1.20%. 우리와 같은 자리, 같은 발상. 단독 저자 프리프린트. 초록 확인",
            ),
            (
                "Caught in the Act(ivation): Pre-Output and Multi-Turn Detection of Credential Exfiltration",
                AX + "2606.04141",
                "Chauhan, Revankar, 2026. 6. 여러 턴 유출을 누적 정보 흐름으로 보고 턴마다 유출 예산을 추적. 턴별 탐지가 놓친 공격을 잡음. 평가셋이 작고 자체 제작이라 예비 결과라고 밝힘. 여러 턴 유출의 '탐지'를 다룬 것은 이번 검색에서 이 1편. 초록 확인",
            ),
            (
                "DeepContext: Stateful Real-Time Detection of Multi-Turn Adversarial Intent Drift",
                AX + "2602.16935",
                "Albrethsen 외, 2026. 2. 턴별 임베딩을 순환 신경망에 넣어 의도가 조금씩 바뀌는 것을 추적. 여러 턴 탈옥 탐지 F1 0.84. 초록 확인",
            ),
            (
                "PsychoPass: Geometric Profiling of Multi-Turn Adversarial LLM Conversations",
                AX + "2606.03136",
                "Ozmen, Majumdar, 2026. 6. 대화를 임베딩 공간의 경로로 보고 모양으로 공격을 예측. 높은 성능은 대부분 턴 수를 특징으로 넣은 탓이었고, 빼면 작지만 일관된 신호가 남음. 시계열 특징을 만들 때의 함정 사례. 초록 확인",
            ),
            (
                "Great, Now Write an Article About That: The Crescendo Multi-Turn LLM Jailbreak Attack",
                AX + "2404.01833",
                "Russinovich, Salem, Eldan, 2024. 4. 평범한 질문으로 시작해 조금씩 수위를 올리는 여러 턴 탈옥 공격. 이 분야의 출발점. 초록 확인",
            ),
            (
                "From Judgment to Interference: Early Stopping LLM Harmful Outputs via Streaming Content Monitoring",
                AX + "2506.09996",
                "Li 외, 2025. 6. 답이 다 나오기 전에 중간에서 멈추는 감시기. 토큰 단위 라벨 29K쌍(FineHarm)으로 학습. 유해 표현이 대상이고 기밀 유출은 아님. 초록 확인",
            ),
            (
                "SentGuard: Sentence-Level Streaming Guardrails for Large Language Models",
                AX + "2606.02041",
                "Yu 외, 2026. 6. 흘러나오는 답을 문장 단위로 묶어 검사하고 확인된 문장만 내보냄. 유해 표현이 대상이고 기밀 유출은 아님. 초록 확인",
            ),
        ],
    ),
    (
        "빅테크 보안·개발 블로그",
        "큰 회사들이 실제로 어떻게 막는지",
        [
            (
                "Google - Mitigating prompt injection attacks with a layered defense strategy",
                "https://blog.google/security/mitigating-prompt-injection-attacks/",
                "Gemini의 다층 방어. 분류기, 마크다운 정화, 사용자 확인 등을 겹침",
            ),
            (
                "Google - Architecting Security for Agentic Capabilities in Chrome",
                "https://security.googleblog.com/2025/12/architecting-security-for-agentic.html",
                "브라우저 에이전트 보안 구조",
            ),
            (
                "Google DeepMind - Advancing Gemini's security safeguards",
                "https://deepmind.google/blog/advancing-geminis-security-safeguards/",
                "모델 자체를 인젝션에 강하게 만드는 작업",
            ),
            (
                "Google - The current state of prompt injections on the web",
                "https://blog.google/security/prompt-injections-web/",
                "웹에 실제로 퍼진 인젝션 현황",
            ),
            (
                "Microsoft MSRC - How Microsoft defends against indirect prompt injection attacks",
                "https://www.microsoft.com/en-us/msrc/blog/2025/07/how-microsoft-defends-against-indirect-prompt-injection-attacks",
                "예방(스포트라이팅), 탐지(Prompt Shields), 피해 완화의 세 겹",
            ),
            (
                "Microsoft Learn - Defend against indirect prompt injection attacks",
                "https://learn.microsoft.com/en-us/security/zero-trust/sfi/defend-indirect-prompt-injection",
                "Zero Trust 문서 안의 인젝션 방어 항목. 우리 제품명과 같은 틀",
            ),
            (
                "Microsoft MSRC - LLMail-Inject 챌린지 결과",
                "https://www.microsoft.com/en-us/msrc/blog/2025/03/announcing-the-winners-of-the-adaptive-prompt-injection-challenge-llmail-inject",
                "방어를 알고 공격하는 적응형 인젝션 대회",
            ),
            (
                "Microsoft - Protecting against indirect prompt injection attacks in MCP",
                "https://developer.microsoft.com/blog/protecting-against-indirect-injection-attacks-mcp/",
                "도구 연결(MCP)에서의 인젝션 방어",
            ),
            (
                "Microsoft Security - Securing gateways and control points",
                "https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/",
                "AI 게이트웨이 자체가 공격 대상이 되는 문제. 우리 제품의 위치와 직접 관련",
            ),
            (
                "Anthropic - Mitigate jailbreaks and prompt injections",
                "https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks",
                "Claude 공식 문서의 탈옥·인젝션 완화 방법",
            ),
            (
                "OpenAI - Safety best practices",
                "https://developers.openai.com/api/docs/guides/safety-best-practices",
                "입력 길이 제한 등 API 안전 수칙",
            ),
            (
                "OpenAI - Safety in building agents",
                "https://developers.openai.com/api/docs/guides/agent-builder-safety",
                "에이전트에서의 인젝션 위험과 대응",
            ),
            (
                "AWS - Securing Amazon Bedrock Agents",
                "https://aws.amazon.com/blogs/machine-learning/securing-amazon-bedrock-agents-a-guide-to-safeguarding-against-indirect-prompt-injections/",
                "간접 인젝션 방어 안내",
            ),
            (
                "AWS - Bedrock Guardrails sensitive information filters",
                "https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-sensitive-filters.html",
                "입출력에서 개인정보를 찾아 가리는 기능. 정규식 사용자 정의 지원",
            ),
            (
                "AWS 기술 블로그 - OWASP 기반 GenAI 보안 실무 점검 가이드",
                "https://aws.amazon.com/ko/blogs/tech/owasp-genai-security-assessment-guide/",
                "한국어. OWASP 항목별 실무 점검",
            ),
            (
                "Cloudflare - Block unsafe prompts with Firewall for AI",
                "https://blog.cloudflare.com/block-unsafe-llm-prompts-with-firewall-for-ai/",
                "LLM 앞단에서 프롬프트를 검사. 우리와 같은 위치의 제품",
            ),
            (
                "Cloudflare - AI Security for Apps 정식 출시",
                "https://blog.cloudflare.com/ai-security-for-apps-ga/",
                "Firewall for AI의 새 이름",
            ),
            (
                "Cloudflare Docs - AI Security for Apps",
                "https://developers.cloudflare.com/waf/detections/ai-security-for-apps/",
                "개인정보, 인젝션, 주제 탐지 세 가지 기능 설명",
            ),
            (
                "Datadog - LLM guardrails best practices",
                "https://www.datadoghq.com/blog/llm-guardrails-best-practices/",
                "운영 관점의 가드레일 적용 방법",
            ),
        ],
    ),
    (
        "연구자·보안업체 블로그",
        "공격 사례와 현장 감각",
        [
            (
                "Simon Willison - The lethal trifecta for AI agents",
                "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/",
                "비공개 데이터, 신뢰 못 할 콘텐츠, 외부 통신 세 가지가 겹치면 위험하다는 틀",
            ),
            (
                "Simon Willison - Design Patterns for Securing LLM Agents",
                "https://simonwillison.net/2025/Jun/13/prompt-injection-design-patterns/",
                "설계 패턴 논문 해설",
            ),
            (
                "Simon Willison - prompt-injection 글 모음",
                "https://simonwillison.net/tags/prompt-injection/",
                "프롬프트 인젝션이라는 말을 만든 사람의 연재. 흐름 파악용",
            ),
            (
                "Embrace The Red - Prompt Injection 글 모음",
                "https://embracethered.com/blog/tags/prompt-injection/",
                "실제 제품에서 데이터를 빼낸 사례들",
            ),
            (
                "Embrace The Red - GitHub Copilot Chat 데이터 유출",
                "https://embracethered.com/blog/posts/2024/github-copilot-chat-prompt-injection-data-exfiltration/",
                "이미지 링크로 대화 내용을 내보내는 수법. 출력 검사가 필요한 이유",
            ),
            (
                "Trail of Bits - prompt-injection 글 모음",
                "https://blog.trailofbits.com/categories/prompt-injection/",
                "보안 감사 회사의 공격 연구",
            ),
            (
                "Trail of Bits - Prompt injection to RCE in AI agents",
                "https://blog.trailofbits.com/2025/10/22/prompt-injection-to-rce-in-ai-agents/",
                "인젝션이 원격 코드 실행까지 이어진 사례",
            ),
            (
                "Lakera - Direct Prompt Injections and Jailbreaks",
                "https://www.lakera.ai/blog/direct-prompt-injections",
                "직접 인젝션과 탈옥 유형 정리",
            ),
            (
                "Lakera - Indirect Prompt Injection",
                "https://www.lakera.ai/blog/indirect-prompt-injection",
                "간접 인젝션 정리",
            ),
            (
                "HiddenLayer - Evaluating Prompt Injection Datasets",
                "https://www.hiddenlayer.com/research/evaluating-prompt-injection-datasets",
                "공개 인젝션 데이터셋들의 품질 평가. 학습 데이터 고를 때 먼저 읽을 것",
            ),
            (
                "ML6 - Inside AI Guardrails: a benchmark on enterprise LLM security",
                "https://www.ml6.eu/en/blog/inside-ai-guardrails-a-benchmark-on-enterprise-llm-security",
                "기업용 가드레일 제품 비교",
            ),
        ],
    ),
    (
        "게이트웨이 구현 참고",
        "우리와 같은 자리에 선 제품과 문서",
        [
            (
                "LiteLLM - Guardrails Quick Start",
                "https://docs.litellm.ai/docs/proxy/guardrails/quick_start",
                "OpenAI 호환 프록시에 가드레일을 붙이는 설정 방식",
            ),
            (
                "LiteLLM - PII, PHI Masking (Presidio)",
                "https://docs.litellm.ai/docs/proxy/guardrails/pii_masking_v2",
                "프록시에서 개인정보를 가리는 구성",
            ),
            ("LiteLLM (GitHub)", GH + "BerriAI/litellm", "오픈소스 AI 게이트웨이"),
            (
                "Kong - AI Prompt Guard 플러그인",
                "https://developer.konghq.com/plugins/ai-prompt-guard/",
                "정규식 허용·차단 목록으로 프롬프트를 거르는 방식. 우리 규칙 단계와 같음",
            ),
            (
                "Portkey - Open Sourcing Guardrails on the Gateway",
                "https://portkey.ai/blog/bringing-guardrails-on-the-gateway/",
                "게이트웨이에 가드레일을 얹은 설계 설명",
            ),
            (
                "Portkey Gateway (GitHub)",
                GH + "Portkey-AI/gateway",
                "가드레일 내장 오픈소스 게이트웨이",
            ),
            (
                "Pillar Security - Securing your AI via AI Gateways",
                "https://www.pillar.security/blog/securing-your-ai-via-ai-gateways",
                "게이트웨이로 보안을 거는 접근의 장단점",
            ),
            (
                "LogRocket - Build a local AI proxy to redact PII before LLMs",
                "https://blog.logrocket.com/build-local-ai-proxy-redact-pii-before-llms/",
                "개인정보를 가리는 로컬 프록시 구현 글",
            ),
        ],
    ),
    (
        "국내 개발 블로그와 사례",
        "한국어 가드레일의 현재 수준",
        [
            (
                "카카오 테크 - Kanana Safeguard 시리즈 소개",
                "https://tech.kakao.com/posts/705",
                "한국어 가드레일 모델 3종 개발기. 반드시 읽을 것",
            ),
            (
                "카카오 - Safeguard by Kanana",
                "https://www.kakaocorp.com/page/detail/11567?lang=ENG",
                "공식 소개 글. 유해 표현, 법적 주의, 프롬프트 공격 세 모델",
            ),
            (
                "Kanana Safeguard-Prompt 2.1B (Hugging Face)",
                HF + "kakaocorp/kanana-safeguard-prompt-2.1b",
                "한국어 프롬프트 공격 탐지 모델. Apache-2.0. 모델 카드 자체 평가 F1 0.844. 사용자 발화만 보고 문맥은 못 봄. 본문 확인",
            ),
            (
                "Kanana Safeguard 모음 (Hugging Face)",
                HF + "collections/kakaocorp/kanana-safeguard",
                "세 모델 내려받기",
            ),
            (
                "KANANA Safeguard 모델 사용 후기 (velog)",
                "https://velog.io/@curious_jin/KANANA-Safeguard-%EB%AA%A8%EB%8D%B8-%EC%82%AC%EC%9A%A9-%ED%9B%84%EA%B8%B0",
                "개인 개발자의 실제 사용기",
            ),
            (
                "삼성SDS - 안전 가드레일 SGuard-v1",
                "https://www.samsungsds.com/kr/research-blog/samsungsds-ai-safety-guardrail-sguard-v1.html",
                "2025. 11. 25. 콘텐트 필터와 우회 공격 필터의 이중 구조. 2B 규모, 한국어 지원, Apache-2.0 공개. 본문 확인",
            ),
            (
                "삼성SDS - LLM에서 자주 발생하는 10가지 주요 취약점",
                "https://www.samsungsds.com/kr/insights/vulnerabilities-in-large-language-models.html",
                "한국어로 된 OWASP 항목 해설",
            ),
            (
                "LY Corp - AI 서비스에 별도 가드레일이 필요한 이유",
                "https://techblog.lycorp.co.jp/ko/safety-and-cost-saving-why-separate-guardrails-are-necessary",
                "2026. 1. 시스템 프롬프트만으로 막으면 정상 질문까지 거절한다는 지적. 별도 가드레일의 비용 이점. 본문 확인",
            ),
            (
                "LY Corp - 코딩 에이전트로 가드레일 모델 고도화",
                "https://techblog.lycorp.co.jp/ko/advancing-guardrail-models-with-coding-agents",
                "취약점 수집·생성을 자동화해 가드레일 모델을 개선한 사례. 우리 데이터 합성 계획과 관련",
            ),
            (
                "S2W - 시큐리티 가드레일, 왜 필요한가",
                "https://s2w.inc/ko/resource/detail/759",
                "국내 보안 기업의 설명 글. 자동 접속 확인은 차단되어 브라우저로 열 것",
            ),
            (
                "국내 LLM 보안, 글로벌의 80% 수준 (이데일리)",
                "https://edaily.co.kr/News/Read?mediaCodeNo=257&newsId=05313606645419400",
                "2026. 4. 24. 숭실대 AI안전성 연구센터가 20종을 평가. 한국어 질의에서 해외 모델도 점수가 떨어짐. 본문 확인",
            ),
            (
                "에임인텔리전스 소개 (SK텔레콤 뉴스룸)",
                "https://news.sktelecom.com/209353",
                "국내 AI 보안 스타트업. 레드팀과 가드레일 제품",
            ),
            (
                "프롬프트 인젝션·RAG 데이터 오염 대비 (디지털투데이)",
                "https://www.digitaltoday.co.kr/news/articleView.html?idxno=548865",
                "RAG 권한 관리 권고",
            ),
        ],
    ),
    (
        "국내 시장과 경쟁 제품",
        "누가 이미 팔고 있고, 고객이 무엇을 불편해하는지",
        [
            (
                "지란지교데이터 - 프롬프트 유출을 막아라",
                "https://www.jirandata.co.kr/blog/tech-now/109",
                "AI필터를 파는 회사의 블로그",
            ),
            (
                "파수 AI - AI DLP 보안 전략",
                "https://datanews.co.kr/news/article.html?no=146594",
                "데이터뉴스 보도. 프롬프트에 입력되는 개인정보·기밀 탐지와 차단",
            ),
            (
                "소만사 - AI DLP·AI EDR 전략",
                "https://www.boannews.com/news/articleView.html?idxno=144476",
                "보안뉴스 보도. WebKeeper AI DLP",
            ),
            (
                "AI 유출방지, DLP가 만능? (네이트 뉴스)",
                "https://news.nate.com/view/20260606n06794",
                "넓은 차단 정책의 오탐과 업무 효율 저하 문제",
            ),
            (
                "기업 52% 생성형 AI 활용, 보안·거버넌스는 미진 (CIO)",
                "https://www.cio.com/article/4151637/",
                "오픈텍스트 조사. 규제 준수가 더 어려워졌다는 응답 59%",
            ),
            (
                "AI·클라우드 보안 2026 설문 (데이터넷)",
                "https://www.datanet.co.kr/news/articleView.html?idxno=214574",
                "2026. 9. 18. AI 활용 81.3%, 데이터 유출 우려 61.3%. 본문 확인",
            ),
        ],
    ),
    (
        "오픈소스 도구와 모델",
        "가져다 쓰거나 비교 대상으로 삼을 것",
        [
            (
                "LLM Guard",
                GH + "protectai/llm-guard",
                "입출력 검사 도구 모음. 우리와 기능이 가장 많이 겹침",
            ),
            (
                "NeMo Guardrails",
                GH + "NVIDIA-NeMo/Guardrails",
                "NVIDIA의 가드레일 툴킷",
            ),
            ("Guardrails AI", GH + "guardrails-ai/guardrails", "출력 검증 프레임워크"),
            (
                "Presidio",
                GH + "microsoft/presidio",
                "개인정보 탐지·가림 프레임워크. 한국어 인식기를 붙여 쓸 수 있는지 검토",
            ),
            ("PurpleLlama", GH + "meta-llama/PurpleLlama", "Meta의 LLM 보안 도구 모음"),
            ("Rebuff", GH + "protectai/rebuff", "프롬프트 인젝션 탐지기"),
            ("Vigil", GH + "deadbits/vigil-llm", "인젝션·탈옥 탐지 도구"),
            (
                "garak",
                GH + "NVIDIA/garak",
                "LLM 취약점 스캐너. 우리 게이트웨이를 공격해 보는 용도",
            ),
            ("PyRIT", GH + "Azure/PyRIT", "Microsoft의 생성형 AI 레드팀 도구"),
            (
                "promptfoo",
                GH + "promptfoo/promptfoo",
                "프롬프트·에이전트 테스트와 레드팀 도구",
            ),
            (
                "Open-Prompt-Injection",
                GH + "liu00222/Open-Prompt-Injection",
                "USENIX 논문의 벤치마크 코드",
            ),
            (
                "InjecGuard",
                GH + "InjecGuard/InjecGuard",
                "오탐을 줄인 탐지 모델의 코드와 데이터",
            ),
            ("AgentDojo", GH + "ethz-spylab/agentdojo", "에이전트 공격·방어 평가 환경"),
            (
                "korean-pii",
                GH + "skan0779/korean-pii",
                "폐쇄망용 한국어 개인정보 탐지·가림. CPU 전용 도커",
            ),
            (
                "deepset/deberta-v3-base-injection",
                HF + "deepset/deberta-v3-base-injection",
                "영어 인젝션 분류기. 비교 기준선",
            ),
            (
                "protectai/deberta-v3-base-prompt-injection-v2",
                HF + "protectai/deberta-v3-base-prompt-injection-v2",
                "영어 인젝션 분류기. 비교 기준선",
            ),
            (
                "meta-llama/Llama-Prompt-Guard-2-86M",
                HF + "meta-llama/Llama-Prompt-Guard-2-86M",
                "Meta의 소형 탈옥 탐지기. 우리가 만들 모델과 크기가 비슷한 기준선",
            ),
            (
                "kiyuyeon/pii-ner-kcelectra",
                HF + "kiyuyeon/pii-ner-kcelectra",
                "한국어 이름·주소·전화번호 인식 모델. 합성 데이터 학습",
            ),
            (
                "1T/veil-pii-ko-lite",
                HF + "1T/veil-pii-ko-lite",
                "한국어 개인정보 탐지 모델. CPU용 경량",
            ),
        ],
    ),
    (
        "데이터셋",
        "학습과 평가에 쓸 후보. 쓰기 전에 라이선스를 직접 확인할 것",
        [
            (
                "deepset/prompt-injections",
                HF + "datasets/deepset/prompt-injections",
                "인젝션·정상 분류 데이터. Apache-2.0",
            ),
            (
                "Lakera/gandalf_ignore_instructions",
                HF + "datasets/Lakera/gandalf_ignore_instructions",
                "Gandalf 게임에서 모은 지시 무시 공격 1,000건. MIT",
            ),
            (
                "leolee99/NotInject",
                HF + "datasets/leolee99/NotInject",
                "공격 단어가 든 정상 문장 339건. 오탐 평가용",
            ),
            (
                "hackaprompt/hackaprompt-dataset",
                HF + "datasets/hackaprompt/hackaprompt-dataset",
                "HackAPrompt 대회 데이터",
            ),
            (
                "JailbreakBench/JBB-Behaviors",
                HF + "datasets/JailbreakBench/JBB-Behaviors",
                "탈옥 평가용 유해 행동 목록",
            ),
            (
                "tensor-trust-data",
                GH + "HumanCompatibleAI/tensor-trust-data",
                "Tensor Trust 게임 데이터",
            ),
            (
                "korean-prompt-injection-registers",
                GH + "JHC56/korean-prompt-injection-registers",
                "한국어. 221개 문장을 8가지 말투로 바꾼 1,768건. 말투에 따른 탐지 편향 평가",
            ),
            (
                "klue/klue",
                HF + "datasets/klue/klue",
                "한국어 이해 벤치마크. 개체명 인식 과제 포함",
            ),
        ],
    ),
]
