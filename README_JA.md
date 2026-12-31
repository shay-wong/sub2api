<div align="center">

<img src="assets/logo.svg" alt="Sub2API Logo" width="128" />

# Sub2API

[![Go](https://img.shields.io/badge/Go-1.27.2-00ADD8.svg)](https://golang.org/)
[![Vue](https://img.shields.io/badge/Vue-3.4+-4FC08D.svg)](https://vuejs.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-336791.svg)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/Redis-7+-DC382D.svg)](https://redis.io/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg)](https://www.docker.com/)

<a href="https://trendshift.io/repositories/21823" target="_blank"><img src="https://trendshift.io/api/badge/repositories/21823" alt="Wei-Shaw%2Fsub2api | Trendshift" width="250" height="55"/></a>

**サブスクリプションクォータ配分のための AI API ゲートウェイプラットフォーム**

[English](README.md) | [中文](README_CN.md) | 日本語

</div>

## ⚠️ 重要なお知らせ

本プロジェクトをご利用になる前に、以下の内容を必ずよくお読みください：

- **🚨 利用規約のリスク**：本プロジェクトの使用は、Anthropic をはじめとする上流プロバイダーの利用規約に違反する可能性があります。ご利用前に各プロバイダーのユーザー規約を必ずご確認ください。使用により生じるすべてのリスクはユーザーご自身が負うものとします。
- **⚖️ 法令遵守**：お住まいの国または地域の法令を遵守した上で本プロジェクトをご利用ください。いかなる違法な目的での使用も固く禁じます。
- **📖 免責事項**：本プロジェクトは技術的な学習および研究の目的でのみ提供されます。本プロジェクトの使用により生じたアカウントの停止、サービスの中断、データの損失、その他一切の直接的または間接的な損害について、作者は一切の責任を負いません。
- **🚫 商用利用の非許諾**：本プロジェクトの開発者は、いかなる個人または組織に対しても、本プロジェクトを利用したいかなる形態の商業運営も一切許諾していません。本プロジェクトの名義で、または本プロジェクトに基づいて行われる商業行為はすべて本プロジェクトおよびその開発者とは無関係であり、それにより生じる一切の紛争、損失、法的責任は行為者自身が負うものとします。

## ❤️ スポンサー

> [こちらに掲載しませんか？](mailto:support@sub2api.org)

<details open>
<summary>クリックで折りたたむ</summary>

<p align="center"><a href="https://wandapi.com/go/sub2api"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/partners/banners/wandapi-en-dark.svg"><img src="assets/partners/banners/wandapi-en.svg" alt="WandAPI" width="100%"></picture></a></p>

**[WandAPI](https://wandapi.com/go/sub2api)** — 本プロジェクトのコアコントリビューターが手がけるエンタープライズグレードの AI モデル API ゲートウェイ。開発者に高品質で安定性の高い AI モデルサービスを提供します。**モデルの真正性を徹底し、水増し・品質低下・モデルのすり替えは一切行わず、すべての呼び出しでモデル本来の実力を発揮します**。1 つの API キーで Claude、GPT、Gemini など世界の主要 30 以上のモデルを利用でき、Claude Code や Codex といった人気の AI コーディングツールに深く対応しています。大規模プロジェクトのリファクタリング、長文コンテキスト推論、長時間の Agent 自律コーディングのいずれにおいても、一貫して安定したモデル体験が得られます。マルチチャネルのスマートルーティングとミリ秒単位の自動フェイルオーバーにより、高負荷な AI コーディングやエンタープライズの本番環境を確実に支えます。

🎁 **限定特典**：[専用リンク](https://wandapi.com/go/sub2api)から登録すると、無料トライアルクレジットを受け取れ、モデルの品質をご自身で体感いただけます。

---

<table>

<tr>
<td width="180"><a href="https://www.openmodel.ai?ref=sub2api"><img src="assets/partners/logos/openmodel.jpg" alt="openmodel" width="150"></a></td>
<td>1つの API で、トップモデルを使い放題！<a href="https://www.openmodel.ai?ref=sub2api">OpenModel</a> は本番環境グレードで高可用性の AI API ゲートウェイに特化し、アプリを真に高速・安定させます：自動フェイルオーバー、最適なチャネルへのスマートルーティング、本番グレードの SLA 保証。単一プロバイダーをはるかに上回る SLA で、安定性をあなたの核心的な競争力にします。</td>
</tr>

<tr>
<td width="180"><a href="https://etok.ai"><img src="assets/partners/logos/etok.png" alt="ETok" width="150"></a></td>
<td>ETok.ai のご支援に感謝します！ETok.ai はワンストップ AI プログラミングツールサービスプラットフォームの構築に取り組んでいます。Claude Code の専用プランと技術コミュニティサービスを提供し、Google Gemini や OpenAI Codex もサポートしています。丁寧に設計されたプランと専門的な技術コミュニティを通じて、開発者に安定したサービス保証と継続的な技術サポートを提供し、AI アシスト プログラミングを真の生産性向上ツールにします。<a href="https://etok.ai">こちら</a>から登録！</td>
</tr>

<tr>
<td width="180"><a href="https://apikey.fan/register?aff=SUB2API"><img src="assets/partners/logos/apikey-fun.png" alt="APIKEY.FUN" width="150"></a></td>
<td>APIKEY.FUN のご支援に感謝します！<a href="https://apikey.fan/register?aff=SUB2API">APIKEY.FUN</a> は sub2api オープンソースプロジェクトのコアコントリビューターの一つであり、オープンで安定した、コストパフォーマンスに優れた AI API アクセスサービスの提供に取り組んでいます。プラットフォームは Claude、OpenAI、Gemini など人気モデルの API 中継サービスをサポートし、価格は公式料金のわずか 7% から。専用リンク <a href="https://apikey.fan/register?aff=SUB2API">APIKEY</a> から登録すると、すべてのチャージで永久 5% 割引をご利用いただけます。</td>
</tr>

<tr>
<td width="180"><a href="https://api.aigocode.dev/invite/SUB2API"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/partners/logos/aigocode-dark.png"><img src="assets/partners/logos/aigocode.png" alt="AIGoCode" width="150"></picture></a></td>
<td>AIGoCode のご支援に感謝します！トークン従量課金だけではない、サブスクリプション型の AI コーディングプラットフォームです。1 つのアカウント・月額プランで Claude Code、Codex、Gemini を使い放題。中国本土から直接接続でき、レスポンスも高速です。<a href="https://api.aigocode.dev/invite/SUB2API">こちらのリンク</a>から購読すると、10% の追加クレジットをプレゼント！</td>
</tr>

<tr>
<td width="180"><a href="https://codex-everywhere.com"><img src="assets/partners/logos/codex-everywhere.jpg" alt="CodexEverywhere" width="150"></a></td>
<td>OpenAI 公式価格のわずか 3% で本物の GPT-5.6 シリーズを提供 — <a href="https://codex-everywhere.com">CodexEverywhere</a> は世界中の開発者にフロンティアモデルへのアクセスを民主化しています。私たちは透明性と誠実さを信条とし、モデル品質は数か月にわたるアクティブなコミュニティの監視によって検証されています。USD および暗号通貨に対応。<a href="https://codex-everywhere.com">codex-everywhere.com</a> で $20 の無料トライアルから始めましょう。</td>
</tr>

<tr>
<td width="180"><a href="https://bestproxy.com/?keyword=a2e8iuol"><img src="assets/partners/logos/bestproxy.png" alt="bestproxy" width="150"></a></td>
<td>Bestproxy のご支援に感謝します！<a href="https://bestproxy.com/?keyword=a2e8iuol">Bestproxy</a> は高純度の住宅IPを提供し、1アカウント1IP専有をサポートしています。実際の家庭ネットワークとフィンガープリント分離を組み合わせることで、リンク環境の分離を実現し、関連付けによるリスク管理の確率を低減します。</td>
</tr>

<tr>
<td width="180"><a href="https://pateway.ai/?ch=1tsfr51"><img src="assets/partners/logos/pateway.png" alt="pateway" width="150"></a></td>
<td>PatewayAI のご支援に感謝します！PatewayAI は、ヘビーAI開発者向けに公式直結を重視した高品質モデルAPIリレーサービスプロバイダーです。Claude 全シリーズおよび Codex シリーズモデルを提供し、100%公式ソースから直接供給 — 偽りなし、水増しなし、検証歓迎。課金は完全透明で、トークン単位の請求書を1件ずつ監査可能です。
エンタープライズ級の高同時接続にも対応し、法人顧客向けに専用管理プラットフォームを提供しています。法人顧客は正式な契約を締結し、請求書の発行が可能です。詳細は公式サイトでお問い合わせください。
<a href="https://pateway.ai/?ch=1tsfr51">こちらのリンク</a>から登録すると、$3 のトライアルクレジットがもらえます。チャージは最大40%オフ、友達紹介で双方にボーナス付与 — 紹介報酬は最大 $150。</td>
</tr>

<tr>
<td width="180"><a href="https://api.pptoken.cc/register?promo=SUB2API"><img src="assets/partners/logos/pptoken.png" alt="pptoken" width="150"></a></td>
<td>PPToken.cc のご支援に感謝します！<a href="https://api.pptoken.cc/register?promo=SUB2API">PPToken.cc</a> は GPT シリーズモデルの API 中継サービスを専門としており、Codex、Claude Code、OpenAI 互換クライアント、Gemini CLI などのツール接続をサポートしています。チャージは 1:1（1元＝1ドル分のクレジット）、GPT モデルは最低 0.16 倍のレート倍率で、総合コストは公式価格の約 2.2% 、最速ファーストトークンは約1秒 — 開発者が低コスト・高速レスポンスで GPT モデル機能にアクセスするのに最適です。テクニカルサポート：24時間365日リアルな人間が対応（ボットではありません）、グループ内で @技術 すれば 10 分以内に返信。スポンサー特典：先着 200 名のユーザーが<a href="https://api.pptoken.cc/register?promo=SUB2API">専用登録リンク</a>から登録し、プロモコード `SUB2API` を入力すると、Codex / Claude Code の無料トライアルクレジットを獲得できます — 最低利用額なし、カード登録不要。
</td>
</tr>

<tr>
<td width="180"><a href="https://veilx.io/#/hello/SJRBRVDV"><img src="assets/partners/logos/veilx.png" alt="veilx" width="150"></a></td>
<td>Veilx のご支援に感謝します！<a href="https://veilx.io/#/hello/SJRBRVDV">Veilx</a> CDN は超大規模 API リクエストシナリオ向けに設計されており、AI 中継サービスと AI API 呼び出しチェーンに対して深く最適化されています。高並列・高頻度リクエスト・大容量トラフィックに容易に対応し、開発者と企業により高速で安定した、低レイテンシの加速体験を提供します。OpenAI、Claude、Gemini などの AI インターフェース中継はもちろん、チャット、画像生成、Embedding、ストリーミング出力などの複雑なシナリオでも、Veilx は応答速度と接続安定性を大幅に向上させ、ネットワーク変動によるタイムアウトや失敗を効果的に削減します。さらに、Veilx は中国三大ネットワーク最適化の高速回線を提供しており、中国本土から海外 AI サービスへのアクセス速度と安定性を大幅に向上させます。グローバル AI 中継プラットフォーム、海外 AI SaaS、越境ビジネス、高並列 API システム展開に特に適しています。AI API のために生まれ、あなたの AI 中継サービスをより速く、より安定して、より安心に。<a href="https://veilx.io/#/hello/SJRBRVDV">購入リンク</a>
</td>
</tr>

<tr>
<td width="180"><a href="https://roxybrowser.com/invite/bgGKG7"><img src="assets/partners/logos/RoxyBrowser.png" alt="RoxyBrowser" width="150"></a></td>
<td>RoxyBrowser のご支援に感謝します！<a href="https://roxybrowser.com/invite/bgGKG7">RoxyBrowser</a> は Sub2API の理想的なパートナーです：ネイティブ統合された Roxy AI Agent と高品質なネイティブ住宅 IP を搭載し、シンプルなコマンドで一括自動化をサポート、マルチアカウント管理のセキュリティと効率を大幅に向上させます！<a href="https://roxybrowser.com/invite/bgGKG7">このリンク</a>から登録すると、無料の住宅 IP パッケージと生涯 10% 割引を獲得できます。
</td>
</tr>

<tr>
<td width="180"><a href="https://nagora.ai/"><img src="assets/partners/logos/nagora.png" alt="Nagora" width="150"></a></td>
<td><a href="https://nagora.ai/">Nagora</a>は、開発者やチーム向けに設計されたマルチモデルAI APIゲートウェイです。1つのアカウントと1つのAPIキーだけで、26種類以上の主要なテキストモデルおよび画像モデルを一元的に利用できます。OpenAI、Anthropic、Geminiの各プロトコルに対応し、Claude Code、Codex、Gemini CLIなどの開発ツールにもシームレスに接続できます。 プラットフォームには、インテリジェントルーティング、自動フェイルオーバー、透明性の高い料金体系、請求の一元管理に加え、予算管理、レート制限、同時実行数の制御機能が備わっています。これにより、個人開発、チームでの共同作業、本番環境におけるAI APIの利用を、より安定的かつ柔軟に管理できます。 既存のアプリケーションを改修する必要はありません。Base URLとAPIキーを置き換えるだけで、最短1分で導入を完了できます。</td>
</tr>

<tr>
<td width="180"><a href="https://s.qiniu.com/u6rQrq"><img src="assets/partners/logos/qiniu.jpg" alt="Qiniu AI" width="150"></a></td>
<td>七牛云AI のご支援に感謝します！七牛云AI は、七牛云（02567.HK）傘下のエンタープライズ向け大規模モデル MaaS プラットフォームです。世界の主要モデル 150+ をワンストップで利用でき、グローバル主要モデルプロバイダーのプロトコルに対応し、テキスト、画像、音声、動画、ファイル処理などのフルモーダル処理能力をカバー。169万を超える企業・開発者ユーザーにサービスを提供しています。Sub2API ユーザー向けの限定特典として、<a href="https://s.qiniu.com/u6rQrq">こちらのリンク</a>から登録すると、企業ユーザーは 1200万 Token、開発者は 300万 Token を無料で獲得できます。</td>
</tr>

<tr>
<td width="180"><a href="https://api.fenno.ai/s/dC4k"><img src="assets/partners/logos/fennoai.jpg" alt="FennoAI" width="150"></a></td>
<td>FennoAI のご支援に感謝します！FennoAI は、企業の研究開発チームと開発者向けの高安定・高性能 API 中継サービスプロバイダーです。OpenAI と Anthropic のプロトコルに対応し、Codex、Claude Code、OpenCode などの主要 AI コーディングツールにシームレスに接続できます。エンタープライズ級の安定性を備え、1 日あたり千億規模の Token 呼び出しに対応。国内外法人間の企業間決済と請求書発行もサポートし、企業の研究開発・調達ニーズに応えます。Sub2API ユーザー限定特典として、<a href="https://api.fenno.ai/s/dC4k">専用リンク</a>からサブスクリプションを購入すると、わずか 1.99 ドルで 50 ドル相当の Coding Plan クレジットを獲得できます。さらに招待報酬にも対応しており、友達の購入で最大 20% の還元を獲得可能。招待が多いほど、報酬も増えます。</td>
</tr>

<tr>
<td width="180"><a href="https://www.rapidproxy.io/?ref=sub2api"><img src="assets/partners/logos/rapidproxy.jpg" alt="RapidProxy" width="150"></a></td>
<td><a href="https://www.rapidproxy.io/?ref=sub2api">RapidProxy</a> は開発者向けのデータ収集プロキシソリューションであり、安定して信頼できる住宅用プロキシサービスを提供します。9,000 万以上のグローバル住宅 IP と 200 以上の国・地域のカバー、インテリジェントなローテーション機構、精密な地域ターゲティング機能により、クローラー、AI データ学習、SEO モニタリング、EC データ分析などのプロジェクトがアクセス制限を突破し、データ収集の効率を高めます。Playwright、Selenium、Puppeteer などの主要な自動化フレームワークに対応し、料金は $0.65/GB から。<a href="https://www.rapidproxy.io/?ref=sub2api">今すぐ無料でお試しください</a>。</td>
</tr>

<tr>
<td width="180"><a href="https://hao.ai"><img src="assets/partners/logos/haoai.png" alt="hao.ai" width="150"></a></td>
<td><a href="https://hao.ai">hao.ai</a> は、開発者とチーム向けの高速で安定した大規模モデル統合 API ゲートウェイです。1 つの API Key と統一されたインターフェースで、GPT、Claude、xAI Grok などの主要モデルに接続でき、OpenAI や Anthropic などの一般的なプロトコルと SDK に対応しています。プラットフォームはモデルルーティング、フェイルオーバー、チーム管理、完全な呼び出しログを提供し、モデル価格は公式参考価格の 1.5 割から。よりシンプルに、より安定して、より低コストに AI アプリケーションを構築できます。</td>
</tr>

<tr>
<td width="180"><a href="https://www.swiftproxy.net/?ref=sub2api"><img src="assets/partners/logos/swiftprox.png" alt="Swiftproxy" width="150"></a></td>
<td>Swiftproxy は開発者向けの高性能プロキシソリューションで、安定して信頼できるレジデンシャルおよび静的レジデンシャルプロキシサービスを提供します。9,000 万以上のクリーンな住宅 IP を保有し、グローバルカバレッジ、柔軟なローテーション、精密なジオターゲティングにより、Web スクレイピング、AI オートメーション、ブラウザ自動化、SEO モニタリング、マルチアカウント管理などのプロジェクトがアクセス制限を克服し、ワークフロー効率を向上させます。HTTP(S) および SOCKS5 プロトコルに対応し、Playwright、Selenium、Puppeteer などの主要な自動化ツールと統合可能。動的プロキシトラフィックは使い切るまで期限切れなし、無料テストも利用可能 — <a href="https://www.swiftproxy.net/?ref=sub2api">今すぐ無料テストを開始</a>！</td>
</tr>

<tr>
<td width="180"><a href="https://www.axisnow.io/zh/docs/guide/sub2api"><img src="assets/partners/logos/axisnow.jpg" alt="AxisNow" width="150"></a></td>
<td>AxisNow で Sub2API を保護・高速化<br>中国本土のユーザー向けに最適化された回線を提供し、WAF とレート制御で API の入口を保護します。自社構築またはサブスクリプションの CDN エッジノードに対応しています。<a href="https://www.axisnow.io/zh/docs/guide/sub2api">Sub2API 導入ガイドを見る →</a></td>
</tr>

<tr>
<td width="180"><a href="https://pp.dog/register?aff=SUB2API"><img src="assets/partners/logos/ppdog.png" alt="PP.dog" width="150"></a></td>
<td><a href="https://pp.dog/register?aff=SUB2API">PP.dog</a> は自社運用の大規模アカウントプールを持つソースレベルの API ゲートウェイで、下流の中継ステーションや高頻度開発者向けに API ゲートウェイリレーサービスを提供し、アカウントプールの自主構築にかかるすべての手間を省きます。✅ ソース直供：自社運用の大規模アカウントプール、中間マージンなし；🧧 コスト最強：総合レート倍率わずか 0.03x、コストは公式の 0.35% のみ；🚀 超高速体験：ファーストトークンレイテンシ 1 秒未満、公式ネイティブ API に匹敵するスムーズさ。<a href="https://www.pp.dog/register?aff=SUB2API">今すぐ PP.dog に接続</a></td>
</tr>

<tr>
<td width="180"><a href="https://colaproxy.com/?utm_source=sub2api&utm_medium=sub2api&ref=sub2api"><img src="assets/partners/logos/cola-proxy.jpg" alt="ColaProxy" width="150"></a></td>
<td>ColaProxy は、Web スクレイピング、自動化、マルチアカウント管理向けに構築された高品質な住宅プロキシを提供します。有効期限なしのトラフィックで無料トライアルが利用でき、料金は $0.3/GB から、無制限の同時接続とインテリジェントな IP ローテーションにより、よりスムーズで安定したプロキシ体験を実現します。割引コード COLA10 で 10% オフ、信頼性の高い住宅プロキシでプロジェクトを今すぐスケールしましょう。<a href="https://colaproxy.com/?utm_source=sub2api&utm_medium=sub2api&ref=sub2api">ColaProxy を始める</a></td>
</tr>

<tr>
<td width="180"><a href="https://x.com/chenju_ai"><img src="assets/partners/logos/chenju_ai.png" alt="Chenju" width="150"></a></td>
<td><a href="https://x.com/chenju_ai">陈局（Chenju）</a>様、本プロジェクトへのご支援ありがとうございます！これはおそらく、この欄で唯一「登録しなくていい」広告枠です。良いオープンソースには対価が払われるべき——というわけで、陈局がご祝儀を包んで作者に一杯おごります。X で <a href="https://x.com/chenju_ai">陈局</a> を見つけて、中継サービスや上流の話、雑談でもどうぞ。</td>
</tr>

<tr>
<td width="180"><a href="https://t.me/AACC8888888"><img src="assets/partners/logos/ooko.ai.png" alt="ooko.ai" width="150"></a></td>
<td>🔑 AI アカウント高価買取｜Gemini · Claude · GPT｜メイン・サブアカウントすべて買取、チャネル問わず歓迎｜従量制での支払いに対応｜大手の一次リソースを求めています、KEY は私が用意します。<br>WeChat：Liuyou-zawd｜Telegram：<a href="https://t.me/AACC8888888">AACC8888888</a></td>
</tr>

<tr>
<td width="180"><a href="https://soleapi.com/r/sub2api"><img src="assets/partners/logos/soleapi.png" alt="SoleAPI" width="150"></a></td>
<td><a href="https://soleapi.com/r/sub2api">SoleAPI</a> 様、本プロジェクトへのご支援ありがとうございます！SoleAPI は開発者と企業向けの AI モデルゲートウェイです。1 つの API キーで Claude、GPT、Gemini をはじめとする 30 以上の主要モデルを利用できます。OpenAI と Anthropic のプロトコルにネイティブ対応しているため、Claude Code、Codex、Cursor や既存の SDK も Base URL を変更するだけで動作します。リクエストはレイテンシと上流の稼働状況に応じてリアルタイムにルーティングされ、ミリ秒単位でバックアップチャネルへ自動フェイルオーバーします。サービス可用性は 99.99%、24 時間 365 日の技術サポートも提供しています。すべての呼び出しは 1 つの請求書にまとめられ、リクエストごとの token 数と費用の内訳をいつでも確認できます。本プロジェクトの<a href="https://soleapi.com/r/sub2api">紹介リンク</a>から登録すると無料トライアルクレジットを受け取れ、友人を招待してチャージしてもらうと継続的にキャッシュバックを獲得できます！</td>
</tr>

<tr>
<td width="180"><a href="https://massivetokens.com/signup?ref=SUB2API"><img src="assets/partners/logos/massivetokens.jpg" alt="Massive Tokens" width="150"></a></td>
<td><a href="https://massivetokens.com/signup?ref=SUB2API">Massive Tokens</a> は、企業や大量に利用する開発者向けに、Claude API を token 単位の卸売価格で提供しています。標準の Anthropic Messages API を提供しているため、Claude Code、Sub2API、LiteLLM、One API とコードを変更せずに連携できます。招待コード SUB2API で登録すると、すべての呼び出しが 5% オフになります。登録後は Telegram グループ @massivetokens (<a href="https://t.me/massivetokens">https://t.me/massivetokens</a>) に参加し、管理者に $10 分のクレジットをリクエストしてください。</td>
</tr>

<tr>
<td width="180"><a href="https://www.dataeyes.vip/?promoter_code=9dkfv2r3"><img src="assets/partners/logos/DataEyesAI.png" alt="DataEyesAI" width="150"></a></td>
<td><a href="https://www.dataeyes.vip/?promoter_code=9dkfv2r3">DataEyesAI</a> は、開発者と企業向けのワンストップ AI API プラットフォームです。統一 API を通じて OpenAI、Claude、Gemini などの主要モデルを利用でき、AI コーディングからテキスト・画像・音声・動画の生成まで幅広く対応しています。Claude Code や Codex などの主要な AI コーディングツールに対応し、従量課金、リアルタイムの利用状況・コスト監視、24時間365日のテクニカルサポートを提供。モデル連携をより手軽にし、開発コストを管理しやすくします。<a href="https://www.dataeyes.vip/?promoter_code=9dkfv2r3">こちらのリンク</a>から新規登録すると、利用クレジットを受け取れます。コード開発からマルチモーダル制作まで、AI 活用をここから始めましょう！</td>
</tr>

<tr>
<td width="180"><a href="https://flewip.com/?utm_source=sub2api&utm_medium=referral&utm_campaign=sub2api"><img src="assets/partners/logos/flewip.jpg" alt="FlewIP" width="150"></a></td>
<td><a href="https://flewip.com/?utm_source=sub2api&utm_medium=referral&utm_campaign=sub2api">FlewIP</a> は、開発者・企業・データ駆動型プロジェクト向けに、信頼性の高いグローバルプロキシソリューションを提供しています。190 以上の国をカバーするレジデンシャルプロキシおよび静的 ISP プロキシ、柔軟なローテーション／スティッキーセッション、HTTP(S)/SOCKS5 対応により、Web スクレイピング、AI ワークフロー、自動化、SEO モニタリング、EC リサーチを強力にサポートします。レジデンシャルプロキシはわずか $0.18/GB から、米国静的 ISP プロキシは $2/IP/月 から利用可能です。有効期限なしのレジデンシャルトラフィックと柔軟な無制限帯域プランにより、運用のスケールも容易になります。<a href="https://flewip.com/?utm_source=sub2api&utm_medium=referral&utm_campaign=sub2api">今すぐ無料トライアルを開始</a>して、FlewIP のグローバルプロキシネットワークをお試しください。</td>
</tr>

<tr>
<td width="180"><a href="https://modelflare.dev/ja/sign-up?utm_source=github&utm_campaign=sub2api"><img src="assets/partners/logos/modelflare.png" alt="Modelflare" width="150"></a></td>
<td>Modelflare：フルスペック、安定、水増しなし。世界の SOTA モデルを、より低いコストで。米国拠点の Havenbyte LLC が運営する Modelflare は、一般的な互換プロトコルを通じて GPT、Claude、Gemini、Grok などの主要モデルに対応し、さらに 40 以上の画像・動画モデルも利用できます。注目はキャッシュ補償です。対象の OpenAI グループ（価格優先・安定・プレミアム）は、1 日のキャッシュヒット率をそれぞれ 65%、75%、85% で保証します。対象リクエストがこの水準に達しない場合、Modelflare が差額を返金し、精算後に利用状況ダッシュボードで確認できます。特別オファー：US$20 を 1 回チャージすると、価格倍率 0.015 倍の GPT 割引グループが解放されます。US$50 を 1 回チャージすると、価格倍率 0.03 倍の Claude 割引グループが解放されます。<a href="https://modelflare.dev/ja/sign-up?utm_source=github&utm_campaign=sub2api">こちらの専用リンク</a>から登録して始めましょう。</td>
</tr>

<tr>
<td width="180"><a href="https://modelgo.ai/?utm_source=sub2api&utm_medium=sponsorship&utm_content=readme&campaign_id=sub2api&ad_group_id=readme"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/partners/logos/modelgo-dark.svg"><img src="assets/partners/logos/modelgo.svg" alt="ModelGo" width="150"></picture></a></td>
<td><a href="https://modelgo.ai/?utm_source=sub2api&utm_medium=sponsorship&utm_content=readme&campaign_id=sub2api&ad_group_id=readme">ModelGo</a> は、オールインワンの AI モデル統合プラットフォームです。1 つの API キーで Claude、GPT、Gemini、DeepSeek などの人気モデルに加え、画像・音声・動画の最新マルチモーダルモデルを利用できます。OpenAI と Anthropic の両 API に互換対応し、Claude Code、Codex、Cursor などのツールとシームレスに連携します。稼働率 99.99%、24 時間 365 日の技術サポートを提供。API 呼び出しごとの費用を確認でき、ダッシュボードで利用状況を可視化し、予算と利用上限も管理できます。🎁 新規登録で最新の DeepSeek V4.1 Flash 1214 モデルが 50% オフ、さらに初回チャージで最大 25 ドル分のボーナスを獲得できます！</td>
</tr>

<tr>
<td width="180"><a href="https://apione.ai/?source=sub2api"><img src="assets/partners/logos/apione.png" alt="APIONE" width="150"></a></td>
<td><a href="https://apione.ai/?source=sub2api">APIONE</a> 様、本プロジェクトへのご支援ありがとうございます！モデルの水増し、プロンプトインジェクション、上流の不安定さにお悩みではありませんか？APIONE は水増しゼロ・インジェクションゼロを徹底し、Claude、GPT、Gemini などの主要モデルに対応、Claude Code や Codex といった AI コーディングツールとも互換性があります。各 API 中継サービスによる上流としての接続も大歓迎です。専用の代理店価格を提供しており、大口のご利用でさらにお得になります！</td>
</tr>

<tr>
<td width="180"><a href="https://www.voyageage.com/register?aff=YKAVXFXU254M"><img src="assets/partners/logos/voyageage.jpg" alt="VoyageAge" width="150"></a></td>
<td><a href="https://www.voyageage.com/register?aff=YKAVXFXU254M">VoyageAge</a> — 1 つの API で、より多くのモデルを、より低コストに。VoyageAge は OpenAI 互換 API を通じて、開発者、チーム、AI スタートアップに主要な AI モデルへの統一アクセスを提供します。競争力のある従量課金料金、透明性の高い利用状況トラッキング、さらに初回チャージ 5% オフをご利用いただけます。<a href="https://www.voyageage.com/register?aff=YKAVXFXU254M">VoyageAge に登録する</a></td>
</tr>

<tr>
<td width="180"><a href="https://kfchost.com/center/routeflex?aff=AFF113318SECT"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/partners/logos/kfchost-dark.svg"><img src="assets/partners/logos/kfchost.svg" alt="KFCHost" width="150"></picture></a></td>
<td>サーバー代の高さにお悩みですか？<a href="https://kfchost.com/center/routeflex?aff=AFF113318SECT">KFCHost</a> は、開発者向けにコストパフォーマンスの高いサーバープランを<strong>月額 $0.99</strong>から提供しています。AI API ゲートウェイの自作、Sub2API のデプロイ、個人サイトの運営、Docker コンテナの実行、オープンソースプロジェクトのホスティングも手軽に始められます。サーバーは KFCHost に任せて、トークンにもっと予算を回しましょう！🔥 今すぐ <a href="https://kfchost.com/center/routeflex?aff=AFF113318SECT">kfchost.com</a> で、費用を抑えてクラウドプロジェクトを始めましょう！</td>
</tr>

</table>

</details>

## 概要

Sub2API は、AI 製品のサブスクリプションから API クォータを配分・管理するために設計された AI API ゲートウェイプラットフォームです。ユーザーはプラットフォームが生成した API キーを通じて上流の AI サービスにアクセスでき、プラットフォームは認証、課金、負荷分散、リクエスト転送を処理します。

## 機能

- **マルチアカウント管理** - 複数の上流アカウントタイプ（OAuth、APIキー）をサポート
  - OpenAI OAuth のアカウント編集画面で、5h・7d・有効期限前のリセット枠自動使用を個別に設定できます。7d のみで発動させるには 7d を有効、5h を無効にします。有効期限までの時間は分・時間・日で指定でき、範囲内になれば使用量が 0 でもリセットを試みます。自動使用には少なくとも 1 つの条件を選択してください。リセットを確認した場合のみローカルのレート制限を解除します。編集画面では最も早く期限を迎える枠の発動予定時刻をローカルタイムゾーンで表示し、既に範囲内の場合は次の確認待ちと表示します。情報が不足または無効な場合は、アカウント一覧でクォータを再取得してください。使用量条件により先に発動する場合があります。サービス稼働中は毎分確認し、既存の使用量設定を維持、有効期限条件は既定で無効です。自動使用条件を無効にしても、クォータによるスケジューリング停止は維持されます。
  - Codex のインポートは workspace とユーザーで識別を分離します。access token のみのデータでも同一の更新可能なアカウントを refresh token を保持して更新でき、同じバッチでメンバーが交互に現れても古い token への巻き戻りを防ぎます。
  - API プロトコルが未設定または無効な Command Code / OpenCode アカウントをインポート後に編集しても、モデル別の自動ルーティングとカスタムプロトコルエンドポイントを維持します。Cline の既定値は Chat Completions のままで、明示的に選択した有効なプロトコルは変更しません。
- **APIキー配布** - ユーザー向けの APIキーの生成と管理
- **ユーザー削除** - ユーザーを削除すると、期限切れや停止中を含む未取消のサブスクリプションもすべて取り消します。サブスクリプションの期間と使用量履歴は保持します。追加設定は不要です。アップグレード前に削除済みのユーザーのサブスクリプションは自動で整理しません。
- **きめ細かな管理者権限** - プロジェクト空間を復元せず、ユーザー一覧で 8 つの管理者権限とグループ・アカウント・プロキシ・サブスクリプションの直接スコープを設定
  - アカウントフォームで上流グループを手動プレビューし、プロキシごとのアカウント総数を確認できるのはスーパー管理者だけです。アカウント管理者は担当アカウントのグループ自動同期を設定できます。
  - グローバルなメールブラックリスト設定はスーパー管理者専用です。対象ユーザーの照合と一括無効化にはユーザー管理権限が必要で、通常ユーザーのみを対象とし、管理者とスーパー管理者は除外します。
  - 管理 MCP を有効にすると、スーパー管理者と通常の管理者の両方が OAuth 同意画面で管理スコープを選択できます。MCP 呼び出しには同意済みの読み取り専用・step-up 制限が引き続き適用され、通常の管理者は現在の機能権限と直接リソース割り当てにも制限されます。グループ割り当てではアカウントへのアクセスは許可されず、権限や割り当てを取り消すと以降の呼び出しが拒否されます。
  - 設定画面の管理者 API キーはスーパー管理者の JWT セッションのみ管理できます。制限付きキーは設定した操作とリソースに限定され、作成者の無効化・降格後は直ちに失効します。通常の管理者には既存の権限と直接リソース割り当てが適用されます。
  - Claude リセット枠の照会と引き換えには、アカウント管理権限と対象アカウントへの直接権限が必要です。グループ権限のみでは `403` を返し、上流呼び出しや冪等結果の再利用を行いません。全アカウント範囲とスーパー管理者は引き続き利用できます。
  - Codex 招待資格の更新と招待の送信には、アカウントへの直接権限が必要です。グループ権限のみの場合は `403` を返し、OpenAI へのリクエストやスナップショット更新を行いません。
  - サブスクリプションの一括操作は、実行と冪等レスポンスの再利用の前に各サブスクリプションへの直接権限を確認します。未許可の項目があれば全体を `403` で拒否し、変更しません。グループへの権限だけでは操作できず、権限の取り消し後は以前の結果も再利用できません。
  - OpenCode Go の使用量設定・照会・更新操作は、同じキーを共有する複数のアカウントに影響するため、スーパー管理者専用です。制限付き管理者の一覧・詳細では、未許可の同一キーアカウントの使用量を関連付けません。
- **精密な課金** - トークンレベルの使用量追跡とコスト計算
  - OpenAI キャッシュ書き込みは上流の 30 分・12 時間の区分を保持します。チャネルでは 12 時間の書き込み料金を個別に設定でき、明示的なゼロ料金と Fast/Ultrafast の独自倍率も適用されます。
  - Anthropic の 5 分・1 時間のキャッシュ書き込み明細は Responses と Chat Completions の変換でも保持し、未分類の差分は短い TTL の料金で計算します。入力トークンの計上漏れや二重課金を防ぎます。
  - Fork ではフォールバック後、実際に選択されたグループの料金・倍率・サブスクリプションで精算し、使用量もそのグループに記録します。基本費用が $1 で、`1x` の A グループから `2x` の B グループへ切り替わった場合は $2 です。
  - GPT-6.1 Sol/Terra の長文コンテキスト課金は上流と同じです。OpenAI OAuth/setup-token アカウントはモデル既定の追加料金が免除され、API キーアカウントには料金表と課金設定が適用されます。
  - 処理中の残高予約は、実際に選択されたグループとサブスクリプションに従います。同じグループへの再試行では予約を再利用し、待機中の課金処理は精算まで参照を保持します。
  - Responses WebSocket の後続ターンは、再接続せずに同じグループの更新後の料金を使用します。別のフォールバックグループにルーティングされた場合は、そのグループへの帰属と課金を維持します。
  - Gemini の明示的キャッシュをフォールバック先で作成しても、所有権は元の API キーとグループに保持され、作成・期限延長・キャッシュ参照リクエストは実際の課金グループで精算されます。延長には保存済みの課金グループの現行料金と適用されるサブスクリプションを使用します。課金グループが無効な場合は元のグループへ転嫁せず延長と参照リクエストを拒否します。旧キャッシュは元のグループを使用し、照会・削除・期限短縮は引き続き可能です。
  - Anthropic ストリームを Chat Completions に変換する際、ハートビートの書き込みが失敗するとクライアントへの書き込みを停止し、制限時間内に上流から遅れて届く使用量を収集します。
  - グループ使用量集計では集計境界と保持期間を再検証し、並行変更時の重複、集計漏れ、物理削除待ちの期限切れ記録の再集計を防ぎます。リクエストの実際の課金は変わりません。
- **大容量リクエストの安定性** - 画像履歴などを含む大きな Responses リクエストの終了後、非同期課金でプロセスがクラッシュする問題を修正します。リクエストサイズの上限は変わらず、アップロードのタイムアウトは別途調査が必要です。
  - ディスク経由のリクエストも、デコードと JSON 正規化に共有メモリ予算を適用します。展開後の内容が 64 MiB、または zstd ウィンドウが 8 MiB を超えた場合は、黙って切り詰めず拒否します。
  - ディスク経由のアップロード失敗時は、本文を記録せず受信バイト数と経過時間を記録します。読み取りタイムアウトは HTTP 408、クライアント切断は 499 とし、圧縮ヘッダーの読み取り失敗にも同じ分類を適用します。
- **OpenAI GPT-6 Astra** - 画像入力、`low` から `max` までの推論レベル、最大 922K トークン入力、Priority/Fast、272K の長文コンテキスト料金階層を含む上流のモデル対応を使用します。Fork は完全な Astra カタログ項目も同梱しますが、料金と静的フォールバック規則は上流と同じです。
- **OpenAI GPT-6.2 Sol / Astra** - モデル検出、推論設定、料金、アカウントの利用資格判定に上流の実装を使用します。
- **OpenAI Ultrafast** - Responses、Chat Completions、Responses WebSocket は、最終的な上流モデルと実際に使うアカウント資格情報で利用資格を判定します。OAuth/setup-token アカウントに Ultra Fast の資格がない場合は Fast（`service_tier: "priority"`）へ変更し、ルーティングヒントと課金も最終 tier に揃えます。Pro $200 は GPT-6.2 Sol Ultrafast のみ、Pro $500 は GPT-6 Astra、GPT-6.1 Sol、GPT-6.2 Sol、GPT-6.2 Astra に対応します。workspace または不明なプランには、同じモデルに対する上流カタログの Ultrafast 利用許可が必要です。API キーにはサブスクリプション SKU の規則を適用せず、ローカル生成のモデル一覧も同じ資格判定に従います。
  - 「**グループ → 新規作成/編集**」では Ultrafast 強制が Fast 強制より優先されます。モデルまたは契約が Ultrafast 非対応なら、Fast 強制がオフでも Fast に切り替えます。両方とも既定はオフです。グローバル Fast/Flex ポリシーのフィルター、拒否、Priority 強制は引き続き有効で、自動切り替え後には Fast の規則も確認します。
  - 利用資格のある Ultrafast リクエストは上流のモデル料金を使用します。GPT-6 Astra と GPT-6.1 Sol は Standard の `6 倍`、GPT-6.2 Sol/Astra は `2027-03-01 08:00 UTC` より前は `3 倍`、以後は `6 倍`で、リクエスト時刻を基準にします。モデル固有の倍率がなければ `2 倍`です。
  - 上流でも「**チャネル → モデル料金 → Ultrafast 倍率**」を提供するようになりました。正の値でモデル既定値を上書きし、空欄ではモデル既定値を使用します。Fast 倍率は引き継がず、既存の Fork 設定は保持します。
  - 応答 tier の課金規則も上流と同じで、信頼できる応答は課金 tier を下げる場合のみ反映し、金額はその tier の料金設定から計算します。Codex OAuth/setup-token の `default` 応答では最終送信 tier を維持し、明示的な `priority` 応答では Ultrafast から Priority へ下げられます。自動切り替えには既存の Fast 料金を使い、無料 Fast とチャネル独自料金も適用します。過去の課金記録は変更しません。
- **Codex Desktop のコンテキスト互換** - 呼び出し ID なしで送られる対応済みのページスナップショットと追加クライアントコンテキストには上流の HTTP Responses 互換処理を使用し、追加設定は不要です。通常のツール結果には既存の検証規則を適用します。
- **Claude Fable / Mythos 5.2** - 上流のモデル対応、推論パラメータ変換、キャッシュ書き込み TTL ごとの料金を含む組み込みフォールバック料金を使用します。
- **スマートスケジューリング** - スティッキーセッション付きのインテリジェントなアカウント選択
  - OpenAI ストリームのアイドル期限は上流データの到着で更新します。最初の内容を出力する前のアイドル障害では、アカウントの切り替えは最大 1 回です。
  - `/v1/messages` の推論マッピング・上限・拒否規則は、実際に選択されたグループに従います。フォールバック先に規則がなければ、元のグループの設定を引き継ぎません。
  - モデル一覧のキャッシュ再確認は上流の実装に統合され、同時取得時の重複リクエストを防ぎます。キャッシュの分離と有効期限の動作は変わりません。
- **同時実行制御** - ユーザーごと・アカウントごとの同時実行数制限
  - Anthropic から Chat Completions または Responses への変換ストリームでは、切断後の処理に全体の期限を設け、上流の ping が続いても延長しません。回収した使用量は実際に選択したグループに課金します。明示的な上流 error イベントは課金せず、不正な SSE や変換エラーは成功として扱わずストリームを終了します。
  - どちらの変換でも、複数のイベントに分割されたツール名を復元できます。複数の `data` 行を含む SSE イベントにも対応します。
  - Antigravity は最初の内容を送る前の keepalive がクライアントに届かない場合も、上流の ping が続いていても有限時間でクリーンアップします。
- **レート制限** - 設定可能なリクエスト数およびトークンレート制限
  - OpenAI OAuth でエラーコード `route_rate_limit_exceeded` の 429 を受けた場合、同じアカウントでは再試行しません。アカウントの切り替え回数の上限は変わりません。カスタムルールに一致せず、利用枠を使い切った明確な兆候もない場合は、有効な `Retry-After` の指定時間（最大 7,200 秒）だけアカウントを停止します。指定がないか無効な場合は既存の 429 クールダウン（既定 5 秒、無効化可能）を使います。
  - そのアカウントの対象モデルだけを停止するには、一時停止ルールでステータス `429`、キーワード `route_rate_limit_exceeded`、適用範囲「モデル」、停止時間 1 分を指定します。一致したルールが優先されます。モデルを識別できない場合はアカウント全体を停止します。
- **サブスクリプション上限の扱い** - 選択済みグループの課金事前チェックで日次・週次・月次の使用量上限到達を検出した場合、HTTP `429` と `rate_limit_exceeded` を返し、互換クライアントが恒久的な認可エラーと誤認せずバックオフ再試行できるようにします
- **内蔵決済システム** - EasyPay、Alipay、WeChat Pay、Stripe に対応。ユーザーのセルフサービスチャージが可能で、別途決済サービスのデプロイは不要（[設定ガイド](docs/PAYMENT.md)）
  - 購読の人民元換算には `subscription_usd_to_cny_rate`（`0` は換算無効）を使用し、設定 API では `payment_subscription_usd_to_cny_rate` を使用します。更新時に保存済みの旧倍率を一度だけ移行し、旧倍率 API フィールドの対応は終了します。
  - 上流と同じく、返金が pending の間は対象の残高・購読期間の控除を維持し、失敗した場合に復元します。Fork は重複実行の防止、決済チャネルのスナップショット、補償失敗からの復旧も維持します。Alipay の確認期間は元の返金リクエスト時刻から計算し、復旧処理ではリセットせず、新たな返金再試行時に更新します。信頼できる時刻のない旧レコードは pending のまま照合を待ちます。
- **管理ダッシュボード** - 監視・管理のための Web インターフェース
  - 使用量一覧のモバイル仮想化を維持します。個人の使用履歴とユーザー・API キー・アカウントを指定した検索は、上流と同じく正確な総件数を返します。管理画面の広範囲な一覧は高速ページングを使用し、Fork は正確な総件数も非同期に取得してキャッシュします。アカウントエラーは短いコードを抽出せず、上流と同じアイコンとホバー時の詳細で表示します。
- **外部システム連携** - 外部システム（チケット管理など）を iframe 経由で管理ダッシュボードに埋め込み可能

## エコシステム

Sub2API を拡張・統合するコミュニティプロジェクト:

| プロジェクト | 説明 | 機能 |
|---------|-------------|----------|
| ~~[Sub2ApiPay](https://github.com/touwaeriol/sub2apipay)~~ | ~~セルフサービス決済システム~~ | **内蔵済み** — 決済機能は Sub2API に統合されました。別途デプロイは不要です。[決済設定ガイド](docs/PAYMENT.md)をご参照ください |
| [sub2api-mobile](https://github.com/ckken/sub2api-mobile) | モバイル管理コンソール | ユーザー管理、アカウント管理、監視ダッシュボード、マルチバックエンド切り替えが可能なクロスプラットフォームアプリ（iOS/Android/Web）。Expo + React Native で構築 |

## 技術スタック

| コンポーネント | 技術 |
|-----------|------------|
| バックエンド | Go 1.27.2, Gin, Ent |
| フロントエンド | Vue 3.4+, Vite 5+, TailwindCSS |
| データベース | PostgreSQL 15+ |
| キャッシュ/キュー | Redis 7+ |

---

## Nginx リバースプロキシに関する注意

Sub2API（または CRS）を Nginx でリバースプロキシし、Codex CLI と組み合わせて使用する場合、Nginx の `http` ブロックに以下の設定を追加してください:

```nginx
underscores_in_headers on;
```

Nginx はデフォルトでアンダースコアを含むヘッダー（例: `session_id`）を破棄するため、マルチアカウント構成でのスティッキーセッションルーティングに支障をきたします。

---

## デプロイ

### 方法1: スクリプトによるインストール（推奨）

GitHub Releases からビルド済みバイナリをダウンロードするワンクリックインストールスクリプトです。

#### 前提条件

- Linux サーバー（amd64 または arm64）
- PostgreSQL 15+（インストール済みかつ稼働中）
- Redis 7+（インストール済みかつ稼働中）
- root 権限

#### インストール手順

```bash
curl -sSL https://raw.githubusercontent.com/Wei-Shaw/sub2api/main/deploy/install.sh | sudo bash
```

スクリプトは以下を実行します:
1. システムアーキテクチャの検出
2. 最新リリースのダウンロード
3. バイナリを `/opt/sub2api` にインストール
4. systemd サービスの作成
5. システムユーザーと権限の設定

#### インストール後の作業

```bash
# 1. サービスを起動
sudo systemctl start sub2api

# 2. 起動時の自動起動を有効化
sudo systemctl enable sub2api

# 3. ブラウザでセットアップウィザードを開く
# http://YOUR_SERVER_IP:8080
```

セットアップウィザードでは以下の設定を行います:
- データベース設定
- Redis 設定
- 管理者アカウントの作成

#### アップグレード

**管理ダッシュボード**の左上にある**アップデートを確認**ボタンをクリックすることで、ダッシュボードから直接アップグレードできます。

Web インターフェースでは以下が可能です:
- 新しいバージョンの自動確認
- ワンクリックでのアップデートのダウンロードと適用
- 必要に応じたロールバック

#### よく使うコマンド

```bash
# ステータスを確認
sudo systemctl status sub2api

# ログを表示
sudo journalctl -u sub2api -f

# サービスを再起動
sudo systemctl restart sub2api

# アンインストール
curl -sSL https://raw.githubusercontent.com/Wei-Shaw/sub2api/main/deploy/install.sh | sudo bash -s -- uninstall -y
```

---

### 方法2: Docker Compose（推奨）

PostgreSQL と Redis のコンテナを含む Docker Compose でデプロイします。

#### 前提条件

- Docker 20.10+
- Docker Compose v2+

#### クイックスタート（ワンクリックデプロイ）

自動デプロイスクリプトを使用して簡単にセットアップできます:

```bash
# デプロイ用ディレクトリを作成
mkdir -p sub2api-deploy && cd sub2api-deploy

# デプロイ準備スクリプトをダウンロードして実行
curl -sSL https://raw.githubusercontent.com/Wei-Shaw/sub2api/main/deploy/docker-deploy.sh | bash

# サービスを起動
docker compose up -d

# ログを表示
docker compose logs -f sub2api
```

**スクリプトの動作内容:**
- `docker-compose.local.yml`（`docker-compose.yml` として保存）と `.env.example` をダウンロード
- セキュアな認証情報（JWT_SECRET、TOTP_ENCRYPTION_KEY、POSTGRES_PASSWORD）を自動生成
- 自動生成されたシークレットで `.env` ファイルを作成
- データディレクトリを作成（バックアップ・移行が容易なローカルディレクトリを使用）
- 生成された認証情報を参照用に表示

#### 手動デプロイ

手動でセットアップする場合:

```bash
# 1. リポジトリをクローン
git clone https://github.com/Wei-Shaw/sub2api.git
cd sub2api/deploy

# 2. 環境設定ファイルをコピー
cp .env.example .env
chmod 600 .env

# 3. 設定を編集（セキュアなパスワードを生成）
nano .env
```

**`.env` の必須設定:**

```bash
# PostgreSQL パスワード（必須）
POSTGRES_PASSWORD=your_secure_password_here

# JWT シークレット（推奨 - 再起動後もユーザーのログイン状態を保持）
JWT_SECRET=your_jwt_secret_here

# TOTP 暗号化キー（推奨 - 再起動後も二要素認証を維持）
TOTP_ENCRYPTION_KEY=your_totp_key_here

# オプション: 管理者アカウント
# 空欄の場合、初回起動時にランダムなメールアドレス（ログインユーザー名）とパスワードが自動生成され、ログに出力されます。
# admin@example.com のような推測されやすい値は総当たり攻撃の標的になるため避けてください。
ADMIN_EMAIL=
ADMIN_PASSWORD=

# オプション: カスタムポート
SERVER_PORT=8080
```

**セキュアなシークレットの生成方法:**
```bash
# JWT_SECRET を生成
openssl rand -hex 32

# TOTP_ENCRYPTION_KEY を生成
openssl rand -hex 32

# POSTGRES_PASSWORD を生成
openssl rand -hex 32
```

```bash
# 4. データディレクトリを作成（ローカルバージョンの場合）
mkdir -p data postgres_data redis_data

# 5. すべてのサービスを起動
# オプション A: ローカルディレクトリバージョン（推奨 - 移行が容易）
docker compose -f docker-compose.local.yml up -d

# オプション B: 名前付きボリュームバージョン（シンプルなセットアップ）
docker compose up -d

# 6. ステータスを確認
docker compose -f docker-compose.local.yml ps

# 7. ログを表示
docker compose -f docker-compose.local.yml logs -f sub2api
```

#### デプロイバージョン

| バージョン | データストレージ | 移行 | 推奨用途 |
|---------|-------------|-----------|----------|
| **docker-compose.local.yml** | ローカルディレクトリ | ✅ 容易（ディレクトリ全体を tar） | 本番環境、頻繁なバックアップ |
| **docker-compose.yml** | 名前付きボリューム | ⚠️ docker コマンドが必要 | シンプルなセットアップ |

**推奨:** データ管理が容易な `docker-compose.local.yml`（スクリプトによるデプロイ）を使用してください。

#### アクセス

ブラウザで `http://YOUR_SERVER_IP:8080` を開いてください。

管理者メールアドレス（ログインユーザー名）またはパスワードが自動生成された場合は、ログで確認できます:
```bash
docker compose -f docker-compose.local.yml logs sub2api | grep "Generated admin"
```

#### アップグレード

```bash
# 最新イメージをプルしてコンテナを再作成
docker compose -f docker-compose.local.yml pull
docker compose -f docker-compose.local.yml up -d
```

#### 簡単な移行（ローカルディレクトリバージョン）

`docker-compose.local.yml` を使用している場合、新しいサーバーへの移行が簡単です:

```bash
# 移行元サーバーにて
docker compose -f docker-compose.local.yml down
cd ..
tar czf sub2api-complete.tar.gz sub2api-deploy/

# 新しいサーバーに転送
scp sub2api-complete.tar.gz user@new-server:/path/

# 移行先サーバーにて
tar xzf sub2api-complete.tar.gz
cd sub2api-deploy/
docker compose -f docker-compose.local.yml up -d
```

#### よく使うコマンド

```bash
# すべてのサービスを停止
docker compose -f docker-compose.local.yml down

# 再起動
docker compose -f docker-compose.local.yml restart

# すべてのログを表示
docker compose -f docker-compose.local.yml logs -f

# すべてのデータを削除（注意！）
docker compose -f docker-compose.local.yml down
rm -rf data/ postgres_data/ redis_data/
```

---

### 方法3: Apple container（macOS）

Apple シリコン搭載 Mac と macOS 26 では、Apple `container` 1.1.0 以降を使用して Sub2API、PostgreSQL、Redis の完全なスタックを実行できます:

```bash
git clone https://github.com/Wei-Shaw/sub2api.git
cd sub2api/deploy
./apple-container.sh init
./apple-container.sh up
./apple-container.sh status
```

これはローカル開発および手動運用向けです。本番環境では引き続き Docker Compose を推奨します。ライフサイクル、永続化、アップグレード、制限については [deploy/APPLE_CONTAINER.md](deploy/APPLE_CONTAINER.md) を参照してください。

---

### 方法4: ソースからビルド

開発やカスタマイズのためにソースコードからビルドして実行します。

#### 前提条件

- Go 1.21+
- Node.js 18+
- PostgreSQL 15+
- Redis 7+

#### ビルド手順

```bash
# 1. リポジトリをクローン
git clone https://github.com/Wei-Shaw/sub2api.git
cd sub2api

# 2. pnpm をインストール（未インストールの場合）
npm install -g pnpm

# 3. フロントエンドをビルド
cd frontend
pnpm install
pnpm run build
# 出力先: ../backend/internal/web/dist/

# 4. フロントエンドを組み込んだバックエンドをビルド
cd ../backend
VERSION="$(./scripts/resolve-version.sh)"
go build -tags embed -ldflags="-X main.Version=${VERSION}" -o sub2api ./cmd/server

# 5. 設定ファイルを作成
cp ../deploy/config.example.yaml ./config.yaml

# 6. 設定を編集
nano config.yaml
```

> **注意:** `-tags embed` フラグはフロントエンドをバイナリに組み込みます。このフラグがない場合、バイナリはフロントエンド UI を提供しません。

**`config.yaml` の主要設定:**

```yaml
server:
  host: "0.0.0.0"
  port: 8080
  mode: "release"

database:
  host: "localhost"
  port: 5432
  user: "postgres"
  password: "your_password"
  dbname: "sub2api"

redis:
  host: "localhost"
  port: 6379
  password: ""

jwt:
  secret: "change-this-to-a-secure-random-string"
  expire_hour: 24

default:
  user_concurrency: 5
  user_balance: 0
  api_key_prefix: "sk-"
  rate_multiplier: 1.0
```

`config.yaml` では追加のセキュリティ関連オプションも利用できます:

- `cors.allowed_origins` - CORS 許可リスト
- `security.url_allowlist` - 上流/価格/CRS ホストの許可リスト
- `security.url_allowlist.enabled` - URL バリデーションの無効化（注意して使用）
- `security.url_allowlist.allow_insecure_http` - バリデーション無効時に HTTP URL を許可
- `security.url_allowlist.allow_private_hosts` - プライベート/ローカル IP アドレスを許可
- `security.response_headers.enabled` - 設定可能なレスポンスヘッダーフィルタリングを有効化（無効時はデフォルトの許可リストを使用）
- `security.csp` - Content-Security-Policy ヘッダーの制御
- `billing.circuit_breaker` - 課金エラー時にフェイルクローズ
- `security.trust_forwarded_ip_for_api_key_acl` - 従来の生転送ヘッダーによる上書きを制御（アップグレード互換性のため既定で有効）。無効にすると `server.trusted_proxies` を厳格に使用し、Sub2API に直接接続するプロキシの正確な CIDR のみを指定
- `security.forwarded_client_ip_headers` - サードパーティ CDN のクライアント IP ヘッダーを最大 16 個指定。従来モードが有効な場合のみ、設定順で組み込みヘッダーより先に評価
- `turnstile.required` - リリースモードでの Turnstile 必須化

カスタムクライアント IP ヘッダーは YAML またはカンマ区切りの環境変数で設定できます:

```bash
SECURITY_FORWARDED_CLIENT_IP_HEADERS=True-Client-IP,X-CDN-Client-IP
```

ヘッダー名は検証、正規化、大小文字を区別しない重複排除が行われます。管理画面のセキュリティ設定から再起動せずに更新でき、新規インストールでは YAML/環境変数の既定値を保存し、既存環境ではデータベース値がない場合に補完します。従来モードを無効にするとカスタムおよび組み込みの生転送ヘッダーはすべて無視され、`server.trusted_proxies` のみを使用します。有効にする場合はオリジンへの接続元を CDN/プロキシに制限し、エッジで信頼する全クライアント IP ヘッダーを上書きしてください。移行規則と信頼境界の詳細は [`deploy/EDGE_SECURITY.md`](deploy/EDGE_SECURITY.md) を参照してください。

**⚠️ セキュリティ警告: HTTP URL 設定**

`security.url_allowlist.enabled=false` の場合、システムは最小限の URL バリデーションのみを行い、**デフォルトで HTTP URL を許可**します（開発フレンドリーモード。Docker Compose デプロイのデフォルトも同じです）。本番環境では、以下のように明示的に HTTPS のみに制限することを推奨します:

```yaml
security:
  url_allowlist:
    enabled: false                # 許可リストチェックを無効化
    allow_insecure_http: false    # HTTPS のみ許可（本番環境推奨）
```

**または環境変数で設定:**

```bash
SECURITY_URL_ALLOWLIST_ENABLED=false
SECURITY_URL_ALLOWLIST_ALLOW_INSECURE_HTTP=false
```

**HTTP を許可するリスク:**
- API キーとデータが**平文**で送信される（傍受の危険性）
- **中間者攻撃（MITM）**を受けやすい
- **本番環境には不適切**

**HTTP を使用すべき場面:**
- ✅ ローカルサーバーでの開発・テスト（http://localhost）
- ✅ 信頼できるエンドポイントを持つ内部ネットワーク
- ✅ HTTPS 取得前のアカウント接続テスト
- ❌ 本番環境（HTTPS のみを使用）

**`allow_insecure_http: false` 設定時に HTTP URL で表示されるエラー例:**
```
Invalid base URL: invalid url scheme: http
```

URL バリデーションまたはレスポンスヘッダーフィルタリングを無効にする場合は、ネットワーク層を強化してください:
- 上流ドメイン/IP のエグレス許可リストを適用
- プライベート/ループバック/リンクローカル範囲をブロック
- TLS のみのアウトバウンドトラフィックを強制
- プロキシで機密性の高い上流レスポンスヘッダーを除去

#### ⚠️ 重要：管理者アカウントの作成

初期管理者アカウントは**セットアップウィザード経由でのみ作成**されます（初回起動時に `http://<host>:8080` にアクセス）。`config.yaml` の `default.admin_email` / `default.admin_password` フィールドは**管理者作成には使われません**。テンプレートに残っているのは歴史的経緯によるものです。

上記ステップ 5 で事前に `config.yaml` を作成しているため、**初回起動時にセットアップウィザードはスキップされます**。サーバーは既存の config を検出して通常モードで直接起動し、この時点では `users` テーブルが空のため、初回ログインは `invalid email or password` を返します。

**管理者アカウントを作成する 2 つの方法:**

1. **推奨 — ウィザードに `config.yaml` を自動生成させる:** 上記ステップ 5 をスキップします（`cp` を実行しない）。`./sub2api` を直接起動し、`http://localhost:8080` にアクセスすると、セットアップウィザードがデータベース・Redis・管理者アカウントの設定を案内し、`config.yaml` を自動生成します。

2. **すでに `config.yaml` を作成してしまった場合:** 初回起動前に一時的に退避してウィザードを発生させ、完了後に戻します:
   ```bash
   mv config.yaml config.yaml.bak
   ./sub2api        # ウィザードが http://localhost:8080 で起動し、新しい config.yaml を生成します
   # ウィザード完了後、Ctrl+C でサーバーを停止し、設定を復元します:
   mv config.yaml.bak config.yaml
   ./sub2api        # 通常モードで再起動し、作成した管理者でログインします
   ```

```bash
# 6. アプリケーションを実行
./sub2api
```

#### 開発モード

```bash
# バックエンド（ホットリロード付き）
cd backend
go run ./cmd/server

# フロントエンド（ホットリロード付き）
cd frontend
pnpm run dev
```

#### コード生成

`backend/ent/schema` を編集した場合、Ent + Wire を再生成してください:

```bash
cd backend
go generate ./ent
go generate ./cmd/server
```

---

## OpenAI 画像の出力形式

`/v1/images/generations` と `/v1/images/edits` は、対応する GPT Image 1.5・2・2.5・2.6 モデルにマッピングされた OAuth / Setup Token リクエストを Codex ネイティブ画像エンドポイントへ送ります。2.6 より前のモデルでは、ネイティブ側の 404・405 応答時に Responses へフォールバックできます。

`output_format` と `output_compression` は転送されますが、上流が要求どおりの形式を返すとは限りません。4xx で拒否する場合も、JPEG や SVG を指定しても HTTP 200 と PNG を返す場合もあります。保存時は応答の `output_format`（画像ごとの値を含む）と実データを確認し、拡張子と MIME を実際の形式に合わせてください。形式が異なっていても成功応答の画像と使用量は保持され、課金対象になり得ます。自動再試行は追加の生成と課金につながります。

## シンプルモード

シンプルモードは、フル SaaS 機能を必要とせず、素早くアクセスしたい個人開発者や社内チーム向けに設計されています。

- 有効化: 環境変数 `RUN_MODE=simple` を設定
- 違い: SaaS 関連機能を非表示にし、課金プロセスをスキップ
- セキュリティに関する注意: 本番環境では `SIMPLE_MODE_CONFIRM=true` も設定する必要があります

---

## Antigravity サポート

Sub2API は [Antigravity](https://antigravity.so/) アカウントをサポートしています。認証後、Claude および Gemini モデル用の専用エンドポイントが利用可能になります。

### 専用エンドポイント

| エンドポイント | モデル |
|----------|-------|
| `/antigravity/v1/messages` | Claude モデル |
| `/antigravity/v1beta/` | Gemini モデル |

### Claude Code の設定

```bash
export ANTHROPIC_BASE_URL="http://localhost:8080/antigravity"
export ANTHROPIC_AUTH_TOKEN="sk-xxx"
```

### ハイブリッドスケジューリングモード

Antigravity アカウントはオプションの**ハイブリッドスケジューリング**をサポートしています。有効にすると、汎用エンドポイント `/v1/messages` および `/v1beta/` も Antigravity アカウントにリクエストをルーティングします。

> **⚠️ 警告**: Anthropic Claude と Antigravity Claude は**同じ会話コンテキスト内で混在させることはできません**。グループを使用して適切に分離してください。

---

## プロジェクト構成

```
sub2api/
├── backend/                  # Go バックエンドサービス
│   ├── cmd/server/           # アプリケーションエントリ
│   ├── internal/             # 内部モジュール
│   │   ├── config/           # 設定
│   │   ├── model/            # データモデル
│   │   ├── service/          # ビジネスロジック
│   │   ├── handler/          # HTTP ハンドラー
│   │   └── gateway/          # API ゲートウェイコア
│   └── resources/            # 静的リソース
│
├── frontend/                 # Vue 3 フロントエンド
│   └── src/
│       ├── api/              # API 呼び出し
│       ├── stores/           # 状態管理
│       ├── views/            # ページコンポーネント
│       └── components/       # 再利用可能なコンポーネント
│
└── deploy/                   # デプロイファイル
    ├── docker-compose.yml    # Docker Compose 設定
    ├── .env.example          # Docker Compose 用環境変数
    ├── config.example.yaml   # バイナリデプロイ用フル設定ファイル
    └── install.sh            # ワンクリックインストールスクリプト
```

## スター履歴

<a href="https://star-history.dera.page/#Wei-Shaw/sub2api&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://star-history.dera.page/svg?repos=Wei-Shaw/sub2api&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://star-history.dera.page/svg?repos=Wei-Shaw/sub2api&type=Date" />
   <img alt="Star History Chart" src="https://star-history.dera.page/svg?repos=Wei-Shaw/sub2api&type=Date" />
 </picture>
</a>

---

## ライセンス

本プロジェクトは [GNU Lesser General Public License v3.0](LICENSE)（またはそれ以降のバージョン）の下でライセンスされています。

Copyright (c) 2026 Wesley Liddick

---

<div align="center">

**このプロジェクトが役に立ったら、ぜひスターをお願いします！**

</div>
