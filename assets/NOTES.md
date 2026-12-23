# 项目工作笔记（内部临时文件，不交付）

## 路径
- 新项目：G:/大三课程/融合新闻创作/网页/2/榨菜新闻/
- 原项目：G:/大三课程/融合新闻创作/网页/2/本草小典_副本/（image/ 已整体复制到新项目 image/，另有 video/、assets/）
- 已完成：index.html（导语首页）、assets/common.css
- 待完成：deep.html、data.html、brief.html、media.html、community.html

## 导航（6个按钮，每页一致，当前页加 class="nav-button active"）
index.html 导语 / deep.html 深度报道 / data.html 数据新闻 / brief.html 短消息 / media.html 影像中心 / community.html 评论留言
页脚 links 同上；页脚注明数据来源：重庆市涪陵区人民政府、重庆日报、华龙网、央视新闻等公开报道

## common.css 可用类名
.header .header-left .logo .site-name .site-sub .nav-group .nav-button(.active)
.page-banner .kicker .page-title .page-desc .rule
.sheet（内含 h2/h3/h4/p/ul/ol/.meta/.pull/figure/figcaption/table/th/td）
.footer .links .src-note
变量：--primary #1f4d38｜--primary-light #2f6b4f｜--gold #c8922a｜--clay #8b4a2b｜--paper #f7f2e7｜--ink #2b2b28｜--grey #5f5f57
字体：--font-title 思源宋体/SimSun；--font-body 楷体
引用方式：<link rel="stylesheet" href="assets/common.css">，图片路径写 image/xxx.png（页面在根目录）

## 图片映射（用原有图片替代，全部在 image/）
- 背景.png 云雾山林（全站 body 背景）；导航栏背景.png 深绿纹理（header/footer）
- logo.png 绿金书本+叶片图标
- 背景图片1~7.png 绿色系纹理 → 章节封面/卡片配图
- 文稿1~9.png 食物成品图 → 新闻图片集/产品图
- step1/step2/step3.png 步骤图 → 制作工序（穿串晾晒/腌制/压榨装坛）
- 根茎类.png（人参白盘木桌实拍）、种植养护手册横幅.png、社区-食材.png、社区-银耳羹.png、社区-薄荷.png、文章1.png、quiz-bg.png → 田间/原料/餐桌配图
- avatar1~7.png → 评论区用户头像
- 药材名 png（枸杞/菊花/陈皮/山药/莲子/薏米/赤豆/山楂/甘草/桑葚/玫瑰/百合/荷叶/决明子/砂仁/玉竹/麦冬/红花等）→ 配料/佐餐/产品矩阵配图
- 图标.png、返回箭头.png、养护手册.png、用量指南.png、食用禁忌.png → 小图标/提示卡

## 已核实事实（可直接写入正文）
起源：清光绪二十四年(1898)涪陵城郊洗墨溪商人邱寿安创制，雇工邓炳成(四川资中)以木箱榨去卤水；1899命名"榨菜"（意"经盐腌榨制过的咸菜"）；1912弟邱汉章上海试销设"道生恒"榨菜庄（中国首家榨菜专营店）；1915巴拿马万国博览会金奖；1931陵榨菜作坊达100余家；1995"中国榨菜之乡"；与法国酸黄瓜、德国甜酸甘蓝并称世界三大名腌菜。清道光二十五年(1845)《涪州志·物产》记"包包菜"，"青菜有包有苔，渍盐为菹，甚脆"。
非遗：2008年榨菜传统制作技艺列入第二批国家级非遗（编号Ⅷ-159，类别传统技艺，保护单位涪陵辣妹子集团）；"三清三洗、三腌三榨"，选料—剥皮—穿串—风干脱水—三次腌制—压榨—拌料—装坛发酵，17道工序（另一口径13道工艺28道工序）；2018万绍碧获国家级代表性传承人；2024涪陵榨菜集团入选国家级非遗生产性保护示范基地；2026年12月1日"中餐"列入人类非遗代表作名录，榨菜传统制作技艺作为子项目进入申报清单。
产地：北纬30°，长江与乌江交汇"马鞍型"气候，富含硒/钙/钾的侏罗纪紫色土壤；青菜头（茎瘤芥）白露播种、寒露移栽、立春后收获；富含膳食纤维与15种氨基酸；低盐发酵亚硝酸盐平均低于2mg/kg。
2025产业数据：青菜头74.19万亩、总产量191万吨（同比约+5%）、全产业链产值突破165亿元，三项指标全国首位；16万余户种植农户、2000余户半成品加工户、197家榨菜股份合作社、47家生产企业（含17家重点龙头）；品牌价值379.24亿元（2024年为147亿元）；43万~45万亩绿色标准化原料基地；全球最大青菜头种质资源库（1336份）；3件地理标志证明商标、200余件商标、4件中国驰名商标；2025年入选工信部首批"中国消费名品"（第36位）。
企业：涪陵榨菜集团(002507，全国酱腌菜行业首家上市)2025年营收24.32亿元(+1.88%)、归母净利润7.68亿元、净利率31.58%；乌江品牌2025年市占率51.7%，24个重点省份中23省销量第一；年产能25万吨；在重庆涪陵、四川眉山、辽宁盘锦建基地。
出口：产品销往80多个国家和地区（公司口径91个）；2025年自营出口1.6万吨、5243.9万元，分别+13.3%、+12.1%，出口企业数与总额全国第一；2026年前三季度出口额2.26亿元(+13.6%)；2024年出口额6500多万元(+21%)；出口原料基地备案6.4万亩，具备出口资质企业18户；RCEP生效后澳大利亚泡榨菜税率5%→3%，每单至少省税4000元，累计签证金额超两千万元。
2026.12.9 第九届重庆·涪陵榨菜产业国际博览会发布会：全球首项《榨菜国际标准》ISO 25166:2026 由涪陵区牵头联合中国食品发酵工业研究院制定、ISO发布，"Zhacai"成世界通用名称，配英法俄西阿五语种，统一感官品质/理化指标/安全限量/包装储运；现场集中签约年度订单2.15亿元（国际订单约5000万元）；发布榨菜魔芋爽、乌江榨菜鱼调料、聚下酒下酒菜新品；启动"公路+海运"货运班车经江门直达香港；发布"一碟榨菜寻原乡"文旅线路（榨菜历史记忆馆—乌江榨菜全自动工厂—渝东南农科院—江北街道二渡村—长涪汇文创街区）。
智造：投资3300万元升级7条自动化生产线、新增产能1000吨/年；17条智能生产线，精准控盐、充氮锁鲜、16道品控关口；减盐超30%轻盐系列；乌江涪陵榨菜绿色智能化生产基地一期占地880亩(2023.4—2026.12)，36.5万㎡厂房、20万m³原料窖池、2万m³豆瓣酱晒池、3万㎡智能立体仓库，达产后年产20万吨榨菜+10万吨泡菜+5万吨川调酱料；二期140亩规划未来榨菜研发中心、非遗体验中心、榨菜博物馆、农产品展示中心、国家榨菜检测中心；"百年榨菜、百亿乌江"战略，新增28万吨智能化生产线，建榨菜行业灯塔工厂，2030年产销量突破65万吨；"十五五"末210亿元产值目标；2026年起每年切块1200万元设榨菜产业发展专项引导基金，预计每年撬动社会资本5000万元。
产业大脑：数据仓库+能力中心+多跨场景+产业"驾驶舱"，打通种加销管服，连接16万农户与41家生产企业；五大场景"种菜帮手、加工助手、营销高手、监管能手、服务好手"；智能调度窖池（"哪个窖池快满了…根据距离和容量生成调度方案"）；"现在卖菜点点手机就可以了"。
种业农机：海拔600米以上发展"渝早100"鲜食早熟品种，600米以下推广"涪优928""渝直90"加工良种，全年发放良种2.1万斤实现全域良种化；"渝直90"双低（低皮筋低空心）双宜（宜直播宜育苗移栽），罗云镇干龙坝村测产平均单菜头1.5斤、亩产可达7500斤，直播每亩省人工200元以上，机播效率提高10倍以上，2025年示范约2000亩辐射全市4万亩；"渝机6号"全国首个宜机收品种（2024育成，与大白菜远缘杂交）；"渝榨168"兼顾企业与菜农；2022年全国首台青菜头收获机，机收效率提高3倍，全程机械化每亩节本增效超500元；近六年推广"良种+良机+良法"300余万亩、新增效益超6亿元；化肥减量30.81%、亩产3232.15公斤（罗云示范基地）。
机制与富民："两价两单一链"利益联结（订单保收益、雨水节前收购指导价、明确加工户利润）；农资集中采购；升级种植收益保险提供3.95亿元风险保障；"企业+专业合作社+农户"；亩均综合产值两万元以上（稻菜轮作5000多元+精深加工约1万元+三产至少5000元）；种植户人均榨菜纯收入2873元（2024年另一口径3224元）；龙潭镇龙腾社区任浩淼稻菜轮作"加起来差不多6000元"。
人物：彭荣贵（80后，江北街道李寺村，2013年3万元返乡创业，坚持传统风脱水技艺，注册"渝贵""彭婆婆"商标，手工榨菜第五代传人）；万绍碧（国家级非遗代表性传承人，辣妹子集团）；胡敏（焦石人，城里卖干咸菜十几年，靠咸菜买房买车）；张前丰（青菜头种植大户，用产业大脑客户端）；黄小林（窖池调度）；沈进娟、宋树民（市农科院农机所，攻关全程机械化）；赵开宇/张小明（集团国际事业部）；曾杰（数字涪陵公司产品负责人）；胡剑弦（区特色农业产业发展中心主任）；区委书记黎勇"从产品输出、规模领跑，向标准定义行业、规则引领全球"。
文旅：江北街道二渡村"世界榨菜第一村"3000亩农文旅基地；涪陵榨菜历史记忆馆2024年1月25日开馆（崇义街道红光社区5组邱家大院，2009年市级文物保护单位）；2026年3月手工榨菜技能竞赛39支队伍、首次引入20名大众品鉴官；2025年12月25日榨菜文化进校园（城七校兴馥校区，舞蹈《榨菜飘香》）；"嚼着喝的榨菜咖啡"一天卖出668杯；2022年入选国家首批中小企业特色产业集群。

## 原 community.html 必须保留的功能结构（改造为榨菜主题）
数据：usersData = [{id,name,avatar,unread,lastMsg,history:[{type:'me'|'other',text}]}] 共7人
函数：switchCommunityTab(tab,el) / renderMessageList() / openChat(id) / renderChatHistory(user) / backToMessageList() / sendMessage() / handleEnter(e) / scrollToBottom() / openSharingModal(i) / closeSharingModal(e) / previewContribImage(inp) / submitContribution()
DOM id：global-badge, header-count, messageListContainer, community-message, community-chat-detail, chatMessagesArea, chatInput, chat-target-avatar, chat-target-name, community-experience, community-contribution, community-sharing, community-collection, contrib-title, contrib-desc, contrib-img-input, contrib-img-preview-container, contrib-img-preview, contrib-list-container, sharing-modal, modal-img, modal-title, modal-desc, modal-author, empty-collection-msg
类名：community-container(grid 280px 1fr, height calc(100vh-120px)) / community-sidebar / sidebar-item(.active) / feature-left / message-badge / community-content / community-tab-content(.active) / message-header / message-title / message-count / message-item / message-avatar / message-unread / message-info / message-user / message-text / chat-view-container / chat-header / back-to-msg-btn / chat-user-info / chat-user-avatar / chat-user-name / chat-messages-area / chat-bubble / bubble-me / bubble-other / chat-time-divider / chat-input-area / chat-input / chat-send-btn / experience-header / experience-title / post-btn / experience-list / experience-post / post-user-info / user-avatar / user-meta / user-name / post-time / post-content / post-images / post-footer / like-btn / comment-btn / sharing-grid / sharing-card / sharing-img / sharing-text / sharing-title / sharing-desc / sharing-footer / sharing-author / sharing-likes / modal-overlay(.active) / modal-content / modal-close / modal-img / modal-title / modal-desc / collection-card / contrib-item
配色沿用 common.css 变量（把 #006400 换成 var(--primary)，#228b22 换成 var(--primary-light)）
气泡色：--chat-bg-me #dcf8c6 → 改 #e8f0d8；--chat-bg-other #fff
留言区主题话题：对涪陵榨菜的印象、泡面CP、行李箱里的那包榨菜、家乡味道、减盐与健康、榨菜咖啡等

## 待办
1. deep.html：5篇深度报道（列表页+正文，可同页折叠/弹窗或分节呈现）
2. data.html：数据新闻（纯 CSS/JS 手绘图表，不依赖外部图表库；含来源说明）
3. brief.html：2则短消息（倒金字塔结构）
4. media.html：新闻图片集（栅格+灯箱）+ 新闻短视频（若 ffmpeg 可用则用现有图片生成 mp4，否则用 CSS Ken Burns 动效播放器）
5. community.html：保留原留言/聊天/发布/收藏功能，内容全部换为榨菜主题
6. 检查 ffmpeg 是否可用：ffmpeg -version
