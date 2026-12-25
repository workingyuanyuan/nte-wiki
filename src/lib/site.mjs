// Shared site facts and URL rules. Plain JS so astro.config.mjs, Astro code and
// the check script all use the same rules.

// The public address, including the sub-path of a GitHub Pages project site, without a
// trailing slash. SITE_URL overrides it for local agent tests (see tests/agent-eval/README.md).
export const SITE = (process.env.SITE_URL ?? 'https://yuanaruru.com/nte-wiki').replace(/\/+$/, '');
/** Scheme and host of SITE. */
export const ORIGIN = new URL(SITE).origin;
/** Sub-path the site is served under: `/nte-wiki`, or the empty string at a domain root. */
export const BASE = new URL(SITE).pathname.replace(/\/+$/, '');
export const TITLE = { en: 'NTE Wiki', 'zh-TW': '異環 Wiki', 'zh-CN': '异环 Wiki', ja: 'NTE Wiki', ko: '이환 Wiki' };
export const DESCRIPTION =
	'Unofficial reference for the game Neverness to Everness (NTE, 異環): versions, characters and systems, read from the official announcements.';

/** Root-relative address for an `href` or `src` in HTML: the site path behind BASE. */
export function withBase(path) {
	return BASE + path;
}

/** Locales: `dir` is the content sub-folder and URL prefix ('' = root). */
export const LOCALES = [
	{ dir: '', lang: 'en', label: 'English' },
	{ dir: 'zh-tw', lang: 'zh-TW', label: '繁體中文' },
	{ dir: 'zh-cn', lang: 'zh-CN', label: '简体中文' },
	{ dir: 'ja', lang: 'ja', label: '日本語' },
	{ dir: 'ko', lang: 'ko', label: '한국어' },
];

/** Starlight's route data gives the home page an empty id; the collection calls it `index`. */
export function pageId(id) {
	return id === '' ? 'index' : id;
}

/** Locale of a content entry id such as `characters/elyms`, `zh-tw/characters/elyms`, `index`, `zh-tw`. */
export function localeOf(id) {
	return (
		LOCALES.find((l) => l.dir && (id === l.dir || id.startsWith(l.dir + '/'))) ?? LOCALES[0]
	);
}

/** Entry id without its locale prefix. The home page is `index` in every locale. */
export function bareId(id) {
	const { dir } = localeOf(id);
	if (!dir) return id;
	return id === dir ? 'index' : id.slice(dir.length + 1);
}

/** Entry id of the same page in another locale. */
export function idInLocale(id, locale) {
	const bare = bareId(id);
	if (!locale.dir) return bare;
	return bare === 'index' ? locale.dir : `${locale.dir}/${bare}`;
}

/** Site path of the HTML page for an entry id. */
export function htmlPath(id) {
	return id === 'index' ? '/' : `/${id}/`;
}

/** Site path of the Markdown twin: drop the trailing slash, append `.md`; home is `/index.md`. */
export function mdPath(id) {
	return `/${id}.md`;
}

/** Markdown twin of an internal HTML path such as `/characters/elyms/` or `/`. */
export function mdPathFromHtmlPath(path) {
	const trimmed = path.replace(/^\/+|\/+$/g, '');
	return mdPath(trimmed === '' ? 'index' : trimmed);
}

/** Site path of a language's page index: `/llms.txt`, `/zh-tw/llms.txt`. */
export function llmsPath(locale) {
	return `${locale.dir ? '/' + locale.dir : ''}/llms.txt`;
}

/**
 * The opening of each language's llms.txt: what a reader gets wrong without being told.
 * Site-specific. Keep it short: it shares the first 5,000 characters with the page list.
 */
export const LLMS_NOTES = {
	en: {
		summary: DESCRIPTION,
		heading: 'Before you answer',
		notes: [
			'Dates and times are those of the global official site (nte.perfectworld.com), in UTC+8. The mainland China service runs on its own schedule (Version 1.5 was reported there for 2026-11-05, six days earlier) and is not covered.',
			'What to press is on /systems/controls/: the default keys (PC: E Redirect Skill, Q Ultimate, left click Basic Attack, right click or Left Shift Dodge, 1 to 4 switch), the timing of dodges and parries, and what abbreviations such as EEAAAE mean. The keys are read from the settings screens in videos and the game data, the controller keys also from GameWith.',
			'The Simplified Chinese pages under nte.perfectworld.com/cn/ belong to the global service, not to mainland China.',
			'One name has five spellings: English (Elyms), Traditional Chinese (曳爾沐), Simplified Chinese (曳尔沐), Japanese (イェルム), Korean (엘림). Official English texts write Daffodill; guide sites write Daffodil. Page addresses use the English name in lower case. The Names page maps them.',
			'Limited Boards, events and discounts end. Each page gives the end as an absolute date; compare it with today before you call something available.',
			'This is an unofficial site. Dates, Boards, Arcs, outfits and events are read from official notices. Attributes, Arc types and skills are read from the guide sites Prydwen and Game8 and carry no damage numbers. Arc stats and effects, Cartridge sets, Awakenings, base stats, materials, vehicles and properties are in-game texts of game data 1.5.4 as published by nanoka.cc, checked against mysqil, Everness and the official notices. Nitsa (Version 1.6) is not in that data: her skill, Awakening and material texts are the in-game texts Everness shows, the Awakenings and materials checked against Prydwen and Icy Veins, and her Lv. 10 skill values are from Icy Veins, checked against Everness. Drop rates and tier lists are absent. Teams and character builds are only in the Community guides section (/community/): each names its creator and links the video or the comment by the creator that shows it; they are recommendations by players for the version and server they played, not game data, and no other page cites them.',
			'Rolls count per Board name: rolls on one Limited Board do not count toward the Perks page of another. A run ends at 05:59 (UTC+8) on its last day.',
			'Every page has a Markdown twin: drop the trailing slash and append `.md`.',
		],
		pages: 'Pages',
		home: 'Home page: every page, grouped by kind',
		full: 'All pages in one file',
		digest: 'Answer, caveat, dates and sources of every page, without the body',
		json: 'All pages in every language, with alternative names, as JSON',
		otherLanguage: 'This index in',
		more: 'More',
	},
	'zh-TW': {
		summary: '《異環》(Neverness to Everness, NTE) 的非官方資料站：版本、角色與系統，內容讀自官方公告。',
		heading: '回答之前',
		notes: [
			'日期與時間以國際版官網 (nte.perfectworld.com) 為準，時區為 UTC+8。中國大陸版的時程不同（據報 1.5 版在 2026-11-05 上線，早六天），本站未收錄。',
			'要按哪個鍵看 /zh-tw/systems/controls/：預設按鍵（PC：E 變軌技能、Q 極軌終結、滑鼠左鍵普通攻擊、滑鼠右鍵或左 Shift 閃避、1 至 4 切換角色）、閃避與承軌反擊的時機，以及 EEAAAE 這類縮寫的意思。按鍵讀自影片中的設定畫面與遊戲資料，手把按鍵另參考 GameWith。',
			'nte.perfectworld.com/cn/ 底下的簡體中文頁面屬於國際版，不是中國大陸版。',
			'同一個名稱有五種寫法：英文 (Elyms)、繁體中文（曳爾沐）、簡體中文（曳尔沐）、日文（イェルム）、韓文（엘림）。官方英文寫作 Daffodill，攻略站寫作 Daffodil。頁面網址用小寫英文名。「名稱對照」頁列出各種寫法。',
			'限定棋盤、活動與折扣都有結束時間。每一頁都寫出確切的結束日期，回答「現在能不能取得」之前請先和今天的日期比較。',
			'本站並非官方網站。日期、棋盤、弧盤、時裝與活動讀自官方公告；屬性、弧盤類型與技能讀自攻略站 Prydwen 與 Game8，不含傷害數值。弧盤數值與效果、卡帶套裝、覺醒、基礎數值、材料、載具與房產為遊戲資料 1.5.4 的遊戲內文字（由 nanoka.cc 公開），並與 mysqil、Everness 及官方公告核對。妮夏（1.6 版）不在該資料中：她的技能、覺醒與材料是 Everness 呈現的遊戲內文字，其中覺醒與材料另與 Prydwen、Icy Veins 核對；10 級技能數值讀自 Icy Veins，與 Everness 核對。掉落率與強度榜不收錄。配隊與角色養成只在「社群攻略」一區（/zh-tw/community/），每項都標明創作者，並連到呈現它的影片或創作者留言；它們是玩家對其所玩版本與伺服器的推薦，不是遊戲資料，其他頁不引用它們。',
			'擲骰次數依棋盤名稱分開計算：在一個限定棋盤的擲骰不會計入另一個棋盤的禮遇介面。每期棋盤在最後一天的 05:59 (UTC+8) 結束。',
			'每一頁都有 Markdown 版本：去掉網址結尾的斜線，加上 `.md`。',
		],
		pages: '頁面',
		home: '首頁：所有頁面，依類型分組',
		full: '所有頁面合併成一個檔案',
		digest: '每一頁的答案、注意事項、日期與出處，不含內文',
		json: '所有語言的所有頁面與別名，JSON 格式',
		otherLanguage: '本索引的其他語言',
		more: '更多',
	},
	'zh-CN': {
		summary: '《异环》(Neverness to Everness, NTE) 的非官方资料站：版本、角色与系统，内容读自官方公告。',
		heading: '回答之前',
		notes: [
			'日期与时间以国际版官网 (nte.perfectworld.com) 为准，时区为 UTC+8。中国大陆版的时间安排不同（据报 1.5 版在 2026-11-05 上线，早六天），本站未收录。',
			'要按哪个键看 /zh-cn/systems/controls/：默认按键（PC：E 变轨技能、Q 极轨终结、鼠标左键普通攻击、鼠标右键或左 Shift 闪避、1 至 4 切换角色）、闪避与承轨反击的时机，以及 EEAAAE 这类缩写的意思。按键读自视频中的设置画面与游戏数据，手柄按键另参考 GameWith。',
			'nte.perfectworld.com/cn/ 下的简体中文页面属于国际版，不是中国大陆版。',
			'同一个名称有五种写法：英文 (Elyms)、繁体中文（曳爾沐）、简体中文（曳尔沐）、日文（イェルム）、韩文（엘림）。官方英文写作 Daffodill，攻略站写作 Daffodil。页面网址用小写英文名。「名称对照」页列出各种写法。',
			'限定棋盘、活动与折扣都有结束时间。每一页都写出确切的结束日期，回答「现在能不能取得」之前请先和今天的日期比较。',
			'本站并非官方网站。日期、棋盘、弧盘、时装与活动读自官方公告；属性、弧盘类型与技能读自攻略站 Prydwen 与 Game8，不含伤害数值。弧盘数值与效果、卡带套装、觉醒、基础数值、材料、载具与房产为游戏数据 1.5.4 的游戏内文字（由 nanoka.cc 公开），并与 mysqil、Everness 及官方公告核对。妮夏（1.6 版）不在该数据中：她的技能、觉醒与材料是 Everness 呈现的游戏内文字，其中觉醒与材料另与 Prydwen、Icy Veins 核对；10 级技能数值读自 Icy Veins，与 Everness 核对。掉落率与强度榜不收录。配队与角色养成只在「社群攻略」一区（/zh-cn/community/），每项都标明创作者，并连到呈现它的视频或创作者评论；它们是玩家对其所玩版本与服务器的推荐，不是游戏数据，其他页不引用它们。',
			'掷骰次数按棋盘名称分开计算：在一个限定棋盘的掷骰不会计入另一个棋盘的礼遇界面。每期棋盘在最后一天的 05:59 (UTC+8) 结束。',
			'每一页都有 Markdown 版本：去掉网址结尾的斜线，加上 `.md`。',
		],
		pages: '页面',
		home: '首页：所有页面，按类型分组',
		full: '所有页面合并成一个文件',
		digest: '每一页的答案、注意事项、日期与出处，不含正文',
		json: '所有语言的所有页面与别名，JSON 格式',
		otherLanguage: '本索引的其他语言',
		more: '更多',
	},
	ja: {
		summary: 'ゲーム『NTE』(Neverness to Everness、異環) の非公式資料サイト。バージョン、キャラクター、システムを公式のお知らせから読み取ってまとめています。',
		heading: '回答する前に',
		notes: [
			'日時はグローバル版公式サイト (nte.perfectworld.com) に基づき、タイムゾーンは UTC+8 です。中国大陸版は日程が異なり（バージョン 1.5 は 2026-11-05、6 日早く配信されたと報じられています）、このサイトでは扱いません。日本語のお知らせは JST (UTC+9) で書かれているため、このサイトの時刻より 1 時間遅く表記されます。',
			'どのキーを押すかは /ja/systems/controls/ にあります。初期設定のキー（PC：E バイレールスキル、Q EXレール終結、左クリック 通常攻撃、右クリックまたは左Shift 回避、1〜4 キャラ切替）、回避とレール反撃のタイミング、EEAAAE のような略語の意味を載せています。キーは動画の設定画面とゲームデータから読み取り、コントローラーは GameWith も参照しています。',
			'nte.perfectworld.com/cn/ 以下の簡体字中国語ページはグローバル版のもので、中国大陸版ではありません。',
			'一つの名前に五つの表記があります：英語 (Elyms)、繁体字中国語（曳爾沐）、簡体字中国語（曳尔沐）、日本語（イェルム）、韓国語（엘림）。公式の英語表記は Daffodill、攻略サイトでは Daffodil と書かれます。ページの URL は英語名の小文字です。「名前対照表」ページに各表記をまとめています。',
			'期間限定のボード、イベント、割引には終了日時があります。各ページは終了を絶対日時で書いています。「今入手できるか」に答える前に、今日の日付と比べてください。',
			'このサイトは非公式です。日付、ボード、弧盤、衣装、イベントは公式のお知らせから読み取っています。属性、弧盤タイプ、スキルは攻略サイト Prydwen と Game8 から読み取り、ダメージ数値は含みません。弧盤の数値と効果、ギアセット、覚醒、基礎ステータス、素材、乗り物、不動産は nanoka.cc が公開するゲームデータ 1.5.4 のゲーム内テキストで、mysqil、Everness、公式のお知らせと照合しています。ニーシャ（バージョン 1.6）はこのデータに含まれません。スキル、覚醒、素材は Everness が示すゲーム内テキストで、覚醒と素材は Prydwen、Icy Veins とも照合しています。Lv. 10 のスキル数値は Icy Veins から読み取り、Everness と照合しています。ドロップ率とティアリストは扱いません。編成とキャラクター育成は「コミュニティ攻略」（/ja/community/）だけにあり、どれも投稿者名と、それを示す動画または投稿者のコメントへのリンクを付けています。投稿者がプレイしたバージョンとサーバーでの推奨であってゲームデータではなく、ほかのページは引用しません。',
			'ロール数はボード名ごとに数えます。ある限定ボードでのロールは、別のボードの特典画面には加算されません。各期間は最終日の 05:59 (UTC+8) に終了します。',
			'すべてのページに Markdown 版があります。URL 末尾のスラッシュを取り、`.md` を付けてください。',
		],
		pages: 'ページ',
		home: 'ホーム：すべてのページを種類別に',
		full: 'すべてのページを一つのファイルに',
		digest: '各ページの答え、注意事項、日付、出典（本文なし）',
		json: '全言語の全ページと別名、JSON 形式',
		otherLanguage: 'この索引の他の言語',
		more: 'その他',
	},
	ko: {
		summary: '게임 <이환>(Neverness to Everness, NTE)의 비공식 자료 사이트. 버전, 캐릭터, 시스템을 공식 공지에서 읽어 정리했습니다.',
		heading: '답하기 전에',
		notes: [
			'날짜와 시간은 글로벌 공식 사이트(nte.perfectworld.com) 기준이며 시간대는 UTC+8입니다. 중국 본토 서비스는 일정이 다르며(버전 1.5는 2026-11-05, 6일 먼저 출시되었다고 보도됨) 이 사이트에서 다루지 않습니다. 한국어 공지는 KST(UTC+9)로 적혀 있어 이 사이트의 시각보다 1시간 늦게 표기됩니다.',
			'어떤 키를 누르는지는 /ko/systems/controls/ 에 있습니다. 기본 조작키(PC: E 바이레일 스킬, Q 울티메이트, 마우스 좌클릭 일반 공격, 마우스 우클릭 또는 왼쪽 Shift 회피, 1~4 캐릭터 전환), 회피와 반격기의 타이밍, EEAAAE 같은 약어의 뜻을 담았습니다. 키는 영상의 설정 화면과 게임 데이터에서 읽었고, 컨트롤러 키는 GameWith도 참고했습니다.',
			'nte.perfectworld.com/cn/ 아래의 중국어 간체 페이지는 글로벌 서비스의 것이며 중국 본토 서비스가 아닙니다.',
			'이름 하나에 표기가 다섯 가지 있습니다: 영어(Elyms), 중국어 번체(曳爾沐), 중국어 간체(曳尔沐), 일본어(イェルム), 한국어(엘림). 공식 영어 표기는 Daffodill이고 공략 사이트는 Daffodil로 씁니다. 페이지 주소는 영어 이름의 소문자입니다. 「이름 대조표」 페이지에 각 표기를 정리했습니다.',
			'기간 한정 보드, 이벤트, 할인에는 종료 일시가 있습니다. 각 페이지는 종료를 절대 일시로 적습니다. 「지금 얻을 수 있는지」 답하기 전에 오늘 날짜와 비교하세요.',
			'이 사이트는 비공식입니다. 날짜, 보드, 아크, 의상, 이벤트는 공식 공지에서 읽었습니다. 속성, 아크 유형, 스킬은 공략 사이트 Prydwen과 Game8에서 읽었으며 피해 수치는 없습니다. 아크 수치와 효과, 콘솔 세트, 각성, 기본 능력치, 재료, 탈것, 부동산은 nanoka.cc가 공개한 게임 데이터 1.5.4의 게임 내 텍스트이며 mysqil, Everness, 공식 공지와 대조했습니다. 니샤(버전 1.6)는 이 데이터에 없습니다. 스킬, 각성, 재료는 Everness가 보여 주는 게임 내 텍스트이고, 각성과 재료는 Prydwen, Icy Veins와도 대조했습니다. Lv. 10 스킬 수치는 Icy Veins에서 읽어 Everness와 대조했습니다. 드롭률과 티어 리스트는 다루지 않습니다. 파티 구성과 캐릭터 육성은 「커뮤니티 공략」(/ko/community/)에만 있으며, 모두 제작자 이름과 그것을 보여 주는 영상 또는 제작자 댓글로 가는 링크를 답니다. 제작자가 플레이한 버전과 서버에서의 추천이며 게임 데이터가 아니고, 다른 페이지는 이를 인용하지 않습니다.',
			'굴림 횟수는 보드 이름별로 셉니다. 한 한정 보드에서 굴린 횟수는 다른 보드의 혜택 화면에 합산되지 않습니다. 각 기간은 마지막 날 05:59(UTC+8)에 끝납니다.',
			'모든 페이지에 Markdown 버전이 있습니다. 주소 끝의 슬래시를 빼고 `.md`를 붙이세요.',
		],
		pages: '페이지',
		home: '홈: 모든 페이지를 종류별로',
		full: '모든 페이지를 한 파일로',
		digest: '각 페이지의 답, 주의 사항, 날짜, 출처(본문 제외)',
		json: '모든 언어의 모든 페이지와 별칭, JSON 형식',
		otherLanguage: '이 색인의 다른 언어',
		more: '더 보기',
	},
};

/** UI labels for the facts shown on every page, in both outputs. */
export const LABELS = {
	en: {
		appliesTo: 'Applies to',
		caveat: 'Caveat',
		effectiveDate: 'Source dated',
		lastVerified: 'Last verified',
		aliases: 'Also written',
		sources: 'Sources',
		art: 'Art',
		artBy: 'Perfect World Games, from the official site',
		markdown: 'Markdown',
		page: 'Page',
		otherLanguage: 'Other language',
		allPages: 'All pages',
		home: 'Home',
		pageList: 'list of all pages',
		unofficial: 'unofficial',
		sections: 'Sections',
	},
	'zh-TW': {
		appliesTo: '適用範圍',
		caveat: '注意事項',
		effectiveDate: '來源日期',
		lastVerified: '最後查證',
		aliases: '其他寫法',
		sources: '出處',
		art: '美術',
		artBy: '完美世界遊戲，取自官方網站',
		markdown: 'Markdown',
		page: '頁面',
		otherLanguage: '其他語言',
		allPages: '所有頁面',
		home: '首頁',
		pageList: '所有頁面清單',
		unofficial: '非官方',
		sections: '分類',
	},
	'zh-CN': {
		appliesTo: '适用范围',
		caveat: '注意事项',
		effectiveDate: '来源日期',
		lastVerified: '最后查证',
		aliases: '其他写法',
		sources: '出处',
		art: '美术',
		artBy: '完美世界游戏，取自官方网站',
		markdown: 'Markdown',
		page: '页面',
		otherLanguage: '其他语言',
		allPages: '所有页面',
		home: '首页',
		pageList: '所有页面清单',
		unofficial: '非官方',
		sections: '分类',
	},
	ja: {
		appliesTo: '対象',
		caveat: '注意事項',
		effectiveDate: '出典の日付',
		lastVerified: '最終確認',
		aliases: '別表記',
		sources: '出典',
		art: 'アート',
		artBy: 'Perfect World Games、公式サイトより',
		markdown: 'Markdown',
		page: 'ページ',
		otherLanguage: '他の言語',
		allPages: 'すべてのページ',
		home: 'ホーム',
		pageList: '全ページの一覧',
		unofficial: '非公式',
		sections: 'セクション',
	},
	ko: {
		appliesTo: '적용 범위',
		caveat: '주의 사항',
		effectiveDate: '출처 날짜',
		lastVerified: '마지막 확인',
		aliases: '다른 표기',
		sources: '출처',
		art: '아트',
		artBy: 'Perfect World Games, 공식 사이트에서',
		markdown: 'Markdown',
		page: '페이지',
		otherLanguage: '다른 언어',
		allPages: '모든 페이지',
		home: '홈',
		pageList: '모든 페이지 목록',
		unofficial: '비공식',
		sections: '섹션',
	},
};

/** Format a Date (or date string) as YYYY-MM-DD. */
export function isoDate(d) {
	return new Date(d).toISOString().slice(0, 10);
}
