#定义角色
define unknown = Character("???", color="#aaaaaa")
define s = Character("沈墨辰", color="#a8d8ea")
define b = Character("白翔宇", color="#f5c0c0")
define z = Character("曾宇轩",color="#6495ED")
define h = Character("胡可儿",color="#FFE4E1")
define l = Character("李木子",color="#5e8f5e")
define p = Character("潘博文",color="#472323")
define q = Character("秦秀秀",color="#dfe7d5")

# 游戏在此开始
label start:
   
    #初始界面音乐淡出
    stop music fadeout 2.0

    #初始界面背景淡出
    scene main_menu_1
    show main_menu_2
    scene black with Dissolve(1.2)
    pause 0.8
    hide main_menu_1
    hide main_menu_2
    hide black

    #这是最初始的与胡可儿的剧情，对此进行调用函数
    call scene_initialization

    label scene_initialization:
    play sound"audio/wind-and-waves-307526.ogg"
    scene first dream
    "面前是一片平静的海。"
    "海风不断侵扰着我的脸庞，裹挟着咸腥的潮水味。"
    "海平面吞噬着地平线上的一轮圆日。"
    "天空逐渐呈现出一张完美的渐变画卷。"
    "在大海面前永远都可以放下自己的负担，让潮水带走你的不堪。"
    "就让这潮水持续涌动。"

    stop sound
    scene classroom
    unknown "找个人回答一下问题，我看你们都困了。"
    "霎时间海风的声音荡然无存"
    q "你看你们一个个，都困成什么样子，昨天晚上干嘛去了啊？"
    "秦老师的话比海风扑面更加令人清醒。"
    "左边传来的一阵阵推搡感更是将我拉回现实。"
    h "讲哪了讲哪了讲哪了讲哪了讲哪了讲哪了……"
    b "我怎么知道，我也刚刚醒……"
    "旁边的胡可儿睡眼惺忪，露出了万分惊恐的神情。"
    "她迅速翻动课本，试图在空白的书页上找到一些蛛丝马迹。"
    q "怎么都低着个头啊？都心虚吗？"
    "胡可儿翻动书页的速度越来越快。"
    q "白翔宇？就你吧。"
    "一瞬间，我只感到手脚冰凉，跌跌冲冲站了起来。"
    "胡可儿脸上的阴霾一扫而空。"
    q "重复一下问题，防止你一句话也讲不出来：大气受热过程主要三个步骤是什么？我们之前还有一段口诀的。"
    "我靠，这段时间我的地理课一点没听，就和胡可儿一起睡觉了。"
    "胡可儿也翻开书本试着寻找这道题目的答案。"
    b "呃……先是那个太阳照射到大气顶端……"
    "我试着看秦老师的反应。"
    "秦老师拿看傻子的眼神看着我。"
    q "同桌来帮一下忙。"
    "只见胡可儿猛地一震。"
    h "不要啊——————"
    return

    call introduction
    label introduction:
    q "你们两个也太不像话了，别的课科任老师没反映给我，但是我看到你们一上地理课就犯困。"
    q "无论是作为地理老师还是作为班主任，我都看不下去了，离期中考也没几天了，你们之前摸底考也考的不怎么样啊。"