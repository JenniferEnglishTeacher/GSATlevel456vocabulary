// Unit 29 Quiz Data: automobile – transportation
// Converted for this site by the scripts in tools/.
const QUIZ_CONFIG = {
  "groupName": "4000 Essential Words Book 5 U29 - automobile – transportation",
  "gasEndpoint": "https://script.google.com/macros/s/AKfycbzLUqP-nauSjmiHfPXiK3NAV65tYdjAlwqip38TcGdTKqeR_CijuzHYxZDC-sjtRVrr_w/exec"
};

const VOCAB = [
  {
    "word": "automobile",
    "pos": "n.",
    "cn_def": "汽車",
    "en_def": "a car",
    "sentence": "Henry Ford made the {{BLANK}} cheap enough for ordinary families to drive.",
    "cn": "亨利·福特讓汽車便宜到一般家庭都開得起。"
  },
  {
    "word": "candidate",
    "pos": "n.",
    "cn_def": "候選人",
    "en_def": "a person who is trying to be elected or to get a job",
    "sentence": "Each {{BLANK}} for class president gave a short speech before the vote.",
    "cn": "每位班長候選人在投票前都發表了簡短的演說。"
  },
  {
    "word": "confidential",
    "pos": "adj.",
    "cn_def": "機密的",
    "en_def": "meant to be kept secret",
    "sentence": "Your medical records are {{BLANK}}, and no one can see them without your permission.",
    "cn": "你的病歷是機密的，未經你同意任何人都不能看。"
  },
  {
    "word": "corporate",
    "pos": "adj.",
    "cn_def": "企業的；公司的",
    "en_def": "relating to a large company",
    "sentence": "He left his {{BLANK}} job at a big bank to open his own small bakery.",
    "cn": "他辭去大銀行的企業工作，開了自己的小麵包店。"
  },
  {
    "word": "enhance",
    "pos": "v.",
    "cn_def": "增強；提升",
    "en_def": "to make something better or more attractive",
    "sentence": "A little salt will {{BLANK}} the flavor of the soup.",
    "cn": "加一點鹽能提升湯的風味。"
  },
  {
    "word": "era",
    "pos": "n.",
    "cn_def": "時代；年代",
    "en_def": "a period of history that is known for something special",
    "sentence": "The invention of the computer marked the beginning of a new {{BLANK}} in human history.",
    "cn": "電腦的發明標誌著人類歷史上一個新時代的開始。"
  },
  {
    "word": "guideline",
    "pos": "n.",
    "cn_def": "指導方針",
    "en_def": "a rule or piece of advice about how to do something",
    "sentence": "The first {{BLANK}} for writing a good essay is to plan before you begin.",
    "cn": "寫好一篇文章的第一條準則是動筆前先規劃。"
  },
  {
    "word": "incorporate",
    "pos": "v.",
    "cn_def": "併入；包含",
    "en_def": "to include something as part of something larger",
    "sentence": "The architect will {{BLANK}} a small garden into the design of the new library.",
    "cn": "建築師會把一座小花園納入新圖書館的設計中。"
  },
  {
    "word": "interact",
    "pos": "v.",
    "cn_def": "互動；交流",
    "en_def": "to talk and do things with other people",
    "sentence": "Shy children often find it hard to {{BLANK}} with classmates they do not know.",
    "cn": "害羞的孩子常常覺得很難和不認識的同學互動。"
  },
  {
    "word": "interval",
    "pos": "n.",
    "cn_def": "間隔",
    "en_def": "a period of time between two events",
    "sentence": "Trains leave the station at an {{BLANK}} of fifteen minutes.",
    "cn": "火車每隔十五分鐘從車站發出一班。"
  },
  {
    "word": "mobile",
    "pos": "adj.",
    "cn_def": "行動的；可移動的",
    "en_def": "able to move or be moved easily",
    "sentence": "A {{BLANK}} library in a truck visits the mountain villages once a month.",
    "cn": "一座設在卡車上的行動圖書館每個月到山區村落一次。"
  },
  {
    "word": "modify",
    "pos": "v.",
    "cn_def": "修改；更改",
    "en_def": "to change something slightly to improve it",
    "sentence": "We had to {{BLANK}} our travel plans a little because of the typhoon.",
    "cn": "因為颱風，我們不得不稍微修改旅遊計畫。"
  },
  {
    "word": "parallel",
    "pos": "adj.",
    "cn_def": "平行的",
    "en_def": "(of lines) always the same distance apart and never meeting",
    "sentence": "The two roads run {{BLANK}} to each other for miles and never meet.",
    "cn": "這兩條路彼此平行延伸好幾英里，從不交會。"
  },
  {
    "word": "phenomenon",
    "pos": "n.",
    "cn_def": "現象",
    "en_def": "something that happens or exists, especially something unusual",
    "sentence": "A rainbow is a natural {{BLANK}} that appears when the sun shines through rain.",
    "cn": "彩虹是陽光穿過雨水時出現的自然現象。"
  },
  {
    "word": "pollute",
    "pos": "v.",
    "cn_def": "污染",
    "en_def": "to make air, water, or land dirty and harmful",
    "sentence": "Factories that {{BLANK}} the river with waste should be fined.",
    "cn": "用廢棄物污染河川的工廠應該被罰款。"
  },
  {
    "word": "ridicule",
    "pos": "v.",
    "cn_def": "嘲笑；愚弄",
    "en_def": "to make fun of someone in an unkind way",
    "sentence": "It is unkind to {{BLANK}} a classmate for wearing old clothes.",
    "cn": "因為同學穿舊衣服而嘲笑他是很不厚道的。"
  },
  {
    "word": "solar",
    "pos": "adj.",
    "cn_def": "太陽的；日光的",
    "en_def": "relating to or using the sun",
    "sentence": "The house gets its electricity from {{BLANK}} panels on the roof.",
    "cn": "這棟房子的電力來自屋頂上的太陽能板。"
  },
  {
    "word": "territory",
    "pos": "n.",
    "cn_def": "領地；領土",
    "en_def": "land that belongs to a country or is controlled by an animal",
    "sentence": "A male lion will fight any other male that enters its {{BLANK}}.",
    "cn": "公獅會攻擊任何闖入牠領地的其他公獅。"
  },
  {
    "word": "tournament",
    "pos": "n.",
    "cn_def": "錦標賽",
    "en_def": "a competition in which many players or teams play a series of games",
    "sentence": "Sixteen teams will play in the tennis {{BLANK}} next week, and only one will take the cup.",
    "cn": "下星期將有十六支隊伍參加網球錦標賽，只有一隊能奪得獎盃。"
  },
  {
    "word": "transportation",
    "pos": "n.",
    "cn_def": "運輸工具；交通",
    "en_def": "a way of moving people or goods from place to place",
    "sentence": "The subway is the fastest form of public {{BLANK}} in the city.",
    "cn": "捷運是這座城市最快的大眾運輸工具。"
  }
];

const MCQS = [
  {
    "q": "Henry Ford made the ______ cheap enough for ordinary families to drive.",
    "options": [
      "guideline",
      "automobile",
      "era",
      "tournament"
    ],
    "answer": 1,
    "cn": "亨利·福特讓汽車便宜到一般家庭都開得起。",
    "vocabIndex": 0
  },
  {
    "q": "Each ______ for class president gave a short speech before the vote.",
    "options": [
      "automobile",
      "phenomenon",
      "tournament",
      "candidate"
    ],
    "answer": 3,
    "cn": "每位班長候選人在投票前都發表了簡短的演說。",
    "vocabIndex": 1
  },
  {
    "q": "Your medical records are ______, and no one can see them without your permission.",
    "options": [
      "mobile",
      "parallel",
      "confidential",
      "corporate"
    ],
    "answer": 2,
    "cn": "你的病歷是機密的，未經你同意任何人都不能看。",
    "vocabIndex": 2
  },
  {
    "q": "He left his ______ job at a big bank to open his own small bakery.",
    "options": [
      "corporate",
      "confidential",
      "mobile",
      "solar"
    ],
    "answer": 0,
    "cn": "他辭去大銀行的企業工作，開了自己的小麵包店。",
    "vocabIndex": 3
  },
  {
    "q": "A little salt will ______ the flavor of the soup.",
    "options": [
      "pollute",
      "incorporate",
      "interact",
      "enhance"
    ],
    "answer": 3,
    "cn": "加一點鹽能提升湯的風味。",
    "vocabIndex": 4
  },
  {
    "q": "The invention of the computer marked the beginning of a new ______ in human history.",
    "options": [
      "territory",
      "automobile",
      "era",
      "transportation"
    ],
    "answer": 2,
    "cn": "電腦的發明標誌著人類歷史上一個新時代的開始。",
    "vocabIndex": 5
  },
  {
    "q": "The first ______ for writing a good essay is to plan before you begin.",
    "options": [
      "phenomenon",
      "guideline",
      "automobile",
      "era"
    ],
    "answer": 1,
    "cn": "寫好一篇文章的第一條準則是動筆前先規劃。",
    "vocabIndex": 6
  },
  {
    "q": "The architect will ______ a small garden into the design of the new library.",
    "options": [
      "incorporate",
      "modify",
      "enhance",
      "interact"
    ],
    "answer": 0,
    "cn": "建築師會把一座小花園納入新圖書館的設計中。",
    "vocabIndex": 7
  },
  {
    "q": "Shy children often find it hard to ______ with classmates they do not know.",
    "options": [
      "pollute",
      "enhance",
      "modify",
      "interact"
    ],
    "answer": 3,
    "cn": "害羞的孩子常常覺得很難和不認識的同學互動。",
    "vocabIndex": 8
  },
  {
    "q": "Trains leave the station at an ______ of fifteen minutes.",
    "options": [
      "phenomenon",
      "interval",
      "candidate",
      "era"
    ],
    "answer": 1,
    "cn": "火車每隔十五分鐘從車站發出一班。",
    "vocabIndex": 9
  },
  {
    "q": "A ______ library in a truck visits the mountain villages once a month.",
    "options": [
      "confidential",
      "corporate",
      "mobile",
      "solar"
    ],
    "answer": 2,
    "cn": "一座設在卡車上的行動圖書館每個月到山區村落一次。",
    "vocabIndex": 10
  },
  {
    "q": "We had to ______ our travel plans a little because of the typhoon.",
    "options": [
      "modify",
      "ridicule",
      "interact",
      "incorporate"
    ],
    "answer": 0,
    "cn": "因為颱風，我們不得不稍微修改旅遊計畫。",
    "vocabIndex": 11
  },
  {
    "q": "The two roads run ______ to each other for miles and never meet.",
    "options": [
      "confidential",
      "solar",
      "mobile",
      "parallel"
    ],
    "answer": 3,
    "cn": "這兩條路彼此平行延伸好幾英里，從不交會。",
    "vocabIndex": 12
  },
  {
    "q": "A rainbow is a natural ______ that appears when the sun shines through rain.",
    "options": [
      "phenomenon",
      "guideline",
      "automobile",
      "transportation"
    ],
    "answer": 0,
    "cn": "彩虹是陽光穿過雨水時出現的自然現象。",
    "vocabIndex": 13
  },
  {
    "q": "Factories that ______ the river with waste should be fined.",
    "options": [
      "enhance",
      "pollute",
      "interact",
      "incorporate"
    ],
    "answer": 1,
    "cn": "用廢棄物污染河川的工廠應該被罰款。",
    "vocabIndex": 14
  },
  {
    "q": "It is unkind to ______ a classmate for wearing old clothes.",
    "options": [
      "incorporate",
      "interact",
      "ridicule",
      "enhance"
    ],
    "answer": 2,
    "cn": "因為同學穿舊衣服而嘲笑他是很不厚道的。",
    "vocabIndex": 15
  },
  {
    "q": "The house gets its electricity from ______ panels on the roof.",
    "options": [
      "mobile",
      "solar",
      "corporate",
      "parallel"
    ],
    "answer": 1,
    "cn": "這棟房子的電力來自屋頂上的太陽能板。",
    "vocabIndex": 16
  },
  {
    "q": "A male lion will fight any other male that enters its ______.",
    "options": [
      "interval",
      "candidate",
      "era",
      "territory"
    ],
    "answer": 3,
    "cn": "公獅會攻擊任何闖入牠領地的其他公獅。",
    "vocabIndex": 17
  },
  {
    "q": "Sixteen teams will play in the tennis ______ next week, and only one will take the cup.",
    "options": [
      "territory",
      "automobile",
      "tournament",
      "transportation"
    ],
    "answer": 2,
    "cn": "下星期將有十六支隊伍參加網球錦標賽，只有一隊能奪得獎盃。",
    "vocabIndex": 18
  },
  {
    "q": "The subway is the fastest form of public ______ in the city.",
    "options": [
      "transportation",
      "phenomenon",
      "interval",
      "territory"
    ],
    "answer": 0,
    "cn": "捷運是這座城市最快的大眾運輸工具。",
    "vocabIndex": 19
  }
];

const LOOKUP = {
  "automobile": {
    "pos": "n.",
    "en_def": "a car",
    "cn_def": "汽車"
  },
  "candidate": {
    "pos": "n.",
    "en_def": "a person who is trying to be elected or to get a job",
    "cn_def": "候選人"
  },
  "confidential": {
    "pos": "adj.",
    "en_def": "meant to be kept secret",
    "cn_def": "機密的"
  },
  "corporate": {
    "pos": "adj.",
    "en_def": "relating to a large company",
    "cn_def": "企業的；公司的"
  },
  "enhance": {
    "pos": "v.",
    "en_def": "to make something better or more attractive",
    "cn_def": "增強；提升"
  },
  "era": {
    "pos": "n.",
    "en_def": "a period of history that is known for something special",
    "cn_def": "時代；年代"
  },
  "guideline": {
    "pos": "n.",
    "en_def": "a rule or piece of advice about how to do something",
    "cn_def": "指導方針"
  },
  "incorporate": {
    "pos": "v.",
    "en_def": "to include something as part of something larger",
    "cn_def": "併入；包含"
  },
  "interact": {
    "pos": "v.",
    "en_def": "to talk and do things with other people",
    "cn_def": "互動；交流"
  },
  "interval": {
    "pos": "n.",
    "en_def": "a period of time between two events",
    "cn_def": "間隔"
  },
  "mobile": {
    "pos": "adj.",
    "en_def": "able to move or be moved easily",
    "cn_def": "行動的；可移動的"
  },
  "modify": {
    "pos": "v.",
    "en_def": "to change something slightly to improve it",
    "cn_def": "修改；更改"
  },
  "parallel": {
    "pos": "adj.",
    "en_def": "(of lines) always the same distance apart and never meeting",
    "cn_def": "平行的"
  },
  "phenomenon": {
    "pos": "n.",
    "en_def": "something that happens or exists, especially something unusual",
    "cn_def": "現象"
  },
  "pollute": {
    "pos": "v.",
    "en_def": "to make air, water, or land dirty and harmful",
    "cn_def": "污染"
  },
  "ridicule": {
    "pos": "v.",
    "en_def": "to make fun of someone in an unkind way",
    "cn_def": "嘲笑；愚弄"
  },
  "solar": {
    "pos": "adj.",
    "en_def": "relating to or using the sun",
    "cn_def": "太陽的；日光的"
  },
  "territory": {
    "pos": "n.",
    "en_def": "land that belongs to a country or is controlled by an animal",
    "cn_def": "領地；領土"
  },
  "tournament": {
    "pos": "n.",
    "en_def": "a competition in which many players or teams play a series of games",
    "cn_def": "錦標賽"
  },
  "transportation": {
    "pos": "n.",
    "en_def": "a way of moving people or goods from place to place",
    "cn_def": "運輸工具；交通"
  }
};

const EXTRA_GLOSSES = {};
