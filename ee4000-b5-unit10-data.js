// Unit 10 Quiz Data: animate – worthwhile
// Converted for this site by the scripts in tools/.
const QUIZ_CONFIG = {
  "groupName": "4000 Essential Words Book 5 U10 - animate – worthwhile",
  "gasEndpoint": "https://script.google.com/macros/s/AKfycbzLUqP-nauSjmiHfPXiK3NAV65tYdjAlwqip38TcGdTKqeR_CijuzHYxZDC-sjtRVrr_w/exec"
};

const VOCAB = [
  {
    "word": "animate",
    "pos": "adj.",
    "cn_def": "有生命的；活的",
    "en_def": "living; having life",
    "sentence": "Rocks and water are not {{BLANK}} things, but plants and animals are.",
    "cn": "岩石和水不是有生命的東西，但植物和動物是。"
  },
  {
    "word": "classify",
    "pos": "v.",
    "cn_def": "分類；歸類",
    "en_def": "to put things into groups by type",
    "sentence": "Scientists {{BLANK}} animals into groups such as birds, fish, and insects.",
    "cn": "科學家把動物分成鳥類、魚類和昆蟲等類別。"
  },
  {
    "word": "concede",
    "pos": "v.",
    "cn_def": "承認；讓步",
    "en_def": "to admit that something is true, often without wanting to",
    "sentence": "After seeing the photos, he had to {{BLANK}} that his sister had been right all along.",
    "cn": "看了照片之後，他不得不承認妹妹一直都是對的。"
  },
  {
    "word": "concept",
    "pos": "n.",
    "cn_def": "概念；觀念",
    "en_def": "an idea of what something is or how it works",
    "sentence": "Young children find it hard to understand the {{BLANK}} of time.",
    "cn": "幼童很難理解時間的概念。"
  },
  {
    "word": "construct",
    "pos": "v.",
    "cn_def": "建造；構成",
    "en_def": "to build something such as a road or a house",
    "sentence": "The city plans to {{BLANK}} a new bridge across the river next year.",
    "cn": "市政府計畫明年建造一座橫跨河面的新橋。"
  },
  {
    "word": "decade",
    "pos": "n.",
    "cn_def": "十年",
    "en_def": "a period of ten years",
    "sentence": "Prices have doubled over the past {{BLANK}}, from 2015 to 2025.",
    "cn": "從2015年到2025年這過去十年間，物價漲了一倍。"
  },
  {
    "word": "diagram",
    "pos": "n.",
    "cn_def": "圖表；示意圖",
    "en_def": "a simple drawing that shows how something works",
    "sentence": "The teacher drew a {{BLANK}} on the board to show how the heart pumps blood.",
    "cn": "老師在黑板上畫了一張示意圖，說明心臟如何輸送血液。"
  },
  {
    "word": "ferry",
    "pos": "n.",
    "cn_def": "渡輪",
    "en_def": "a boat that carries people and cars across water",
    "sentence": "We took the {{BLANK}} across the river because there was no bridge.",
    "cn": "因為沒有橋，我們搭渡輪過河。"
  },
  {
    "word": "handy",
    "pos": "adj.",
    "cn_def": "方便的；有用的",
    "en_def": "useful and easy to use",
    "sentence": "A small flashlight is {{BLANK}} to have when the power goes out at night.",
    "cn": "晚上停電時，有一支小手電筒很方便。"
  },
  {
    "word": "isolate",
    "pos": "v.",
    "cn_def": "隔離；孤立",
    "en_def": "to keep one person or thing apart from others",
    "sentence": "Hospitals {{BLANK}} patients with dangerous diseases so that others do not get sick.",
    "cn": "醫院把患有危險疾病的病人隔離，以免其他人被傳染。"
  },
  {
    "word": "longing",
    "pos": "n.",
    "cn_def": "渴望",
    "en_def": "a strong feeling of wanting something",
    "sentence": "After two years abroad, she felt a deep {{BLANK}} for her mother's home cooking.",
    "cn": "在國外待了兩年後，她非常渴望吃到媽媽做的家常菜。"
  },
  {
    "word": "numerous",
    "pos": "adj.",
    "cn_def": "許多的；眾多的",
    "en_def": "very many",
    "sentence": "The teacher has received {{BLANK}} complaints, more than fifty in one week, about the homework.",
    "cn": "老師收到許多對作業的抱怨，一個星期就超過五十件。"
  },
  {
    "word": "particle",
    "pos": "n.",
    "cn_def": "粒子；微粒",
    "en_def": "a very small piece of something",
    "sentence": "A tiny {{BLANK}} of dust got into my eye and made it water.",
    "cn": "一粒小小的灰塵跑進我的眼睛，害我流眼淚。"
  },
  {
    "word": "plea",
    "pos": "n.",
    "cn_def": "懇求；請求",
    "en_def": "a serious and emotional request for something",
    "sentence": "The mother made a tearful {{BLANK}} on television for the safe return of her missing son.",
    "cn": "那位母親在電視上含淚懇求讓她失蹤的兒子平安回來。"
  },
  {
    "word": "refrain",
    "pos": "v.",
    "cn_def": "克制；避免",
    "en_def": "to stop yourself from doing something",
    "sentence": "Please {{BLANK}} from talking during the movie so that others can enjoy it.",
    "cn": "看電影時請不要說話，好讓其他人能好好欣賞。"
  },
  {
    "word": "review",
    "pos": "n.",
    "cn_def": "審查；回顧",
    "en_def": "a careful study of something to see if changes are needed",
    "sentence": "The school will carry out a {{BLANK}} of its safety rules after the accident.",
    "cn": "意外發生後，學校將對安全規定進行檢討。"
  },
  {
    "word": "sophisticated",
    "pos": "adj.",
    "cn_def": "複雜精密的；世故的",
    "en_def": "made with advanced design and able to do difficult things",
    "sentence": "This robot is so {{BLANK}} that it can cook, clean, and even answer questions.",
    "cn": "這個機器人非常精密，會煮飯、打掃，甚至還能回答問題。"
  },
  {
    "word": "surrender",
    "pos": "v.",
    "cn_def": "交出；投降",
    "en_def": "to stop fighting and give yourself up",
    "sentence": "With no food or water left, the soldiers had to {{BLANK}} to the enemy.",
    "cn": "糧食和水都用完了，士兵們只好向敵人投降。"
  },
  {
    "word": "upright",
    "pos": "adj.",
    "cn_def": "直立的；挺直的",
    "en_def": "standing or sitting straight up",
    "sentence": "Please keep your seat {{BLANK}} while the plane is taking off.",
    "cn": "飛機起飛時請將椅背豎直。"
  },
  {
    "word": "worthwhile",
    "pos": "adj.",
    "cn_def": "值得的",
    "en_def": "good or useful enough to spend time, money, or effort on",
    "sentence": "The long climb was {{BLANK}} because the view from the top was wonderful.",
    "cn": "這段漫長的攀爬很值得，因為山頂的景色美極了。"
  }
];

const MCQS = [
  {
    "q": "Rocks and water are not ______ things, but plants and animals are.",
    "options": [
      "worthwhile",
      "animate",
      "upright",
      "numerous"
    ],
    "answer": 1,
    "cn": "岩石和水不是有生命的東西，但植物和動物是。",
    "vocabIndex": 0
  },
  {
    "q": "Scientists ______ animals into groups such as birds, fish, and insects.",
    "options": [
      "concede",
      "construct",
      "refrain",
      "classify"
    ],
    "answer": 3,
    "cn": "科學家把動物分成鳥類、魚類和昆蟲等類別。",
    "vocabIndex": 1
  },
  {
    "q": "After seeing the photos, he had to ______ that his sister had been right all along.",
    "options": [
      "concede",
      "isolate",
      "refrain",
      "construct"
    ],
    "answer": 0,
    "cn": "看了照片之後，他不得不承認妹妹一直都是對的。",
    "vocabIndex": 2
  },
  {
    "q": "Young children find it hard to understand the ______ of time.",
    "options": [
      "longing",
      "diagram",
      "concept",
      "review"
    ],
    "answer": 2,
    "cn": "幼童很難理解時間的概念。",
    "vocabIndex": 3
  },
  {
    "q": "The city plans to ______ a new bridge across the river next year.",
    "options": [
      "isolate",
      "construct",
      "concede",
      "surrender"
    ],
    "answer": 1,
    "cn": "市政府計畫明年建造一座橫跨河面的新橋。",
    "vocabIndex": 4
  },
  {
    "q": "Prices have doubled over the past ______, from 2015 to 2025.",
    "options": [
      "longing",
      "ferry",
      "decade",
      "concept"
    ],
    "answer": 2,
    "cn": "從2015年到2025年這過去十年間，物價漲了一倍。",
    "vocabIndex": 5
  },
  {
    "q": "The teacher drew a ______ on the board to show how the heart pumps blood.",
    "options": [
      "diagram",
      "decade",
      "review",
      "particle"
    ],
    "answer": 0,
    "cn": "老師在黑板上畫了一張示意圖，說明心臟如何輸送血液。",
    "vocabIndex": 6
  },
  {
    "q": "We took the ______ across the river because there was no bridge.",
    "options": [
      "particle",
      "longing",
      "diagram",
      "ferry"
    ],
    "answer": 3,
    "cn": "因為沒有橋，我們搭渡輪過河。",
    "vocabIndex": 7
  },
  {
    "q": "A small flashlight is ______ to have when the power goes out at night.",
    "options": [
      "numerous",
      "animate",
      "handy",
      "upright"
    ],
    "answer": 2,
    "cn": "晚上停電時，有一支小手電筒很方便。",
    "vocabIndex": 8
  },
  {
    "q": "Hospitals ______ patients with dangerous diseases so that others do not get sick.",
    "options": [
      "refrain",
      "concede",
      "classify",
      "isolate"
    ],
    "answer": 3,
    "cn": "醫院把患有危險疾病的病人隔離，以免其他人被傳染。",
    "vocabIndex": 9
  },
  {
    "q": "After two years abroad, she felt a deep ______ for her mother's home cooking.",
    "options": [
      "particle",
      "longing",
      "concept",
      "plea"
    ],
    "answer": 1,
    "cn": "在國外待了兩年後，她非常渴望吃到媽媽做的家常菜。",
    "vocabIndex": 10
  },
  {
    "q": "The teacher has received ______ complaints, more than fifty in one week, about the homework.",
    "options": [
      "numerous",
      "handy",
      "sophisticated",
      "upright"
    ],
    "answer": 0,
    "cn": "老師收到許多對作業的抱怨，一個星期就超過五十件。",
    "vocabIndex": 11
  },
  {
    "q": "A tiny ______ of dust got into my eye and made it water.",
    "options": [
      "diagram",
      "ferry",
      "particle",
      "longing"
    ],
    "answer": 2,
    "cn": "一粒小小的灰塵跑進我的眼睛，害我流眼淚。",
    "vocabIndex": 12
  },
  {
    "q": "The mother made a tearful ______ on television for the safe return of her missing son.",
    "options": [
      "plea",
      "ferry",
      "particle",
      "review"
    ],
    "answer": 0,
    "cn": "那位母親在電視上含淚懇求讓她失蹤的兒子平安回來。",
    "vocabIndex": 13
  },
  {
    "q": "Please ______ from talking during the movie so that others can enjoy it.",
    "options": [
      "construct",
      "refrain",
      "classify",
      "isolate"
    ],
    "answer": 1,
    "cn": "看電影時請不要說話，好讓其他人能好好欣賞。",
    "vocabIndex": 14
  },
  {
    "q": "The school will carry out a ______ of its safety rules after the accident.",
    "options": [
      "concept",
      "ferry",
      "plea",
      "review"
    ],
    "answer": 3,
    "cn": "意外發生後，學校將對安全規定進行檢討。",
    "vocabIndex": 15
  },
  {
    "q": "This robot is so ______ that it can cook, clean, and even answer questions.",
    "options": [
      "sophisticated",
      "upright",
      "animate",
      "numerous"
    ],
    "answer": 0,
    "cn": "這個機器人非常精密，會煮飯、打掃，甚至還能回答問題。",
    "vocabIndex": 16
  },
  {
    "q": "With no food or water left, the soldiers had to ______ to the enemy.",
    "options": [
      "refrain",
      "isolate",
      "surrender",
      "construct"
    ],
    "answer": 2,
    "cn": "糧食和水都用完了，士兵們只好向敵人投降。",
    "vocabIndex": 17
  },
  {
    "q": "Please keep your seat ______ while the plane is taking off.",
    "options": [
      "handy",
      "sophisticated",
      "animate",
      "upright"
    ],
    "answer": 3,
    "cn": "飛機起飛時請將椅背豎直。",
    "vocabIndex": 18
  },
  {
    "q": "The long climb was ______ because the view from the top was wonderful.",
    "options": [
      "animate",
      "worthwhile",
      "numerous",
      "upright"
    ],
    "answer": 1,
    "cn": "這段漫長的攀爬很值得，因為山頂的景色美極了。",
    "vocabIndex": 19
  }
];

const LOOKUP = {
  "animate": {
    "pos": "adj.",
    "en_def": "living; having life",
    "cn_def": "有生命的；活的"
  },
  "classify": {
    "pos": "v.",
    "en_def": "to put things into groups by type",
    "cn_def": "分類；歸類"
  },
  "concede": {
    "pos": "v.",
    "en_def": "to admit that something is true, often without wanting to",
    "cn_def": "承認；讓步"
  },
  "concept": {
    "pos": "n.",
    "en_def": "an idea of what something is or how it works",
    "cn_def": "概念；觀念"
  },
  "construct": {
    "pos": "v.",
    "en_def": "to build something such as a road or a house",
    "cn_def": "建造；構成"
  },
  "decade": {
    "pos": "n.",
    "en_def": "a period of ten years",
    "cn_def": "十年"
  },
  "diagram": {
    "pos": "n.",
    "en_def": "a simple drawing that shows how something works",
    "cn_def": "圖表；示意圖"
  },
  "ferry": {
    "pos": "n.",
    "en_def": "a boat that carries people and cars across water",
    "cn_def": "渡輪"
  },
  "handy": {
    "pos": "adj.",
    "en_def": "useful and easy to use",
    "cn_def": "方便的；有用的"
  },
  "isolate": {
    "pos": "v.",
    "en_def": "to keep one person or thing apart from others",
    "cn_def": "隔離；孤立"
  },
  "longing": {
    "pos": "n.",
    "en_def": "a strong feeling of wanting something",
    "cn_def": "渴望"
  },
  "numerous": {
    "pos": "adj.",
    "en_def": "very many",
    "cn_def": "許多的；眾多的"
  },
  "particle": {
    "pos": "n.",
    "en_def": "a very small piece of something",
    "cn_def": "粒子；微粒"
  },
  "plea": {
    "pos": "n.",
    "en_def": "a serious and emotional request for something",
    "cn_def": "懇求；請求"
  },
  "refrain": {
    "pos": "v.",
    "en_def": "to stop yourself from doing something",
    "cn_def": "克制；避免"
  },
  "review": {
    "pos": "n.",
    "en_def": "a careful study of something to see if changes are needed",
    "cn_def": "審查；回顧"
  },
  "sophisticated": {
    "pos": "adj.",
    "en_def": "made with advanced design and able to do difficult things",
    "cn_def": "複雜精密的；世故的"
  },
  "surrender": {
    "pos": "v.",
    "en_def": "to stop fighting and give yourself up",
    "cn_def": "交出；投降"
  },
  "upright": {
    "pos": "adj.",
    "en_def": "standing or sitting straight up",
    "cn_def": "直立的；挺直的"
  },
  "worthwhile": {
    "pos": "adj.",
    "en_def": "good or useful enough to spend time, money, or effort on",
    "cn_def": "值得的"
  }
};

const EXTRA_GLOSSES = {};
