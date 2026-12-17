<script setup lang="ts">
import DefaultTheme from 'vitepress/theme'
import PagefindSearch from './components/PagefindSearch.vue'

const { Layout } = DefaultTheme
</script>

<template>
  <Layout>
    <template #nav-bar-content-before>
      <PagefindSearch mode="modal-trigger" />
    </template>

    <template #not-found>
      <div class="sky-container" style="padding: 64px 24px; max-width: 760px;">
        <div class="sky-card" style="text-align: left;">
          <span class="sky-badge warn">HTTP 404</span>
          <h1 style="margin: 12px 0 10px; font-size: 1.8rem; color: var(--sky-heading);">404｜未找到你访问的页面</h1>
          <p style="color: var(--sky-muted); line-height: 1.7; margin-bottom: 20px;">
            你访问的页面地址可能存在拼写错误或已经调整。你可以通过以下入口快速返回 clash订阅云：
          </p>
          <div style="display: flex; flex-wrap: wrap; gap: 10px;">
            <a href="/" class="sky-btn sky-btn-primary">返回首页</a>
            <a href="/brands/" class="sky-btn sky-btn-outline">34 家品牌数据库</a>
            <a href="/brands/guangsuyun/" class="sky-btn sky-btn-outline">光速云旗舰评测</a>
            <a href="/search/" class="sky-btn sky-btn-outline">站内搜索</a>
            <a href="/sitemap/" class="sky-btn sky-btn-outline">HTML 网站地图</a>
          </div>
        </div>
      </div>
    </template>

    <template #layout-bottom>
      <footer class="sky-footer" data-pagefind-ignore="all">
        <div class="sky-container">
          <div class="sky-footer-grid">
            <div>
              <img src="/brand/logo.svg" alt="clash订阅云" width="152" height="34" style="margin-bottom: 10px;" />
              <p style="font-size: 0.86rem; color: var(--sky-muted); line-height: 1.65; margin: 0 0 10px;">
                clash订阅云（clashvergety.homes）是专注 Clash 订阅服务、多设备网络知识、线路协议观测与透明消费决策的独立中文研究平台。本站非 Clash 官方项目，不提供自建云网络或代理托管服务。
              </p>
              <p style="font-size: 0.82rem; color: var(--sky-muted); margin: 0;">
                纠错、资料反馈与商务联系：Telegram
                <a href="https://t.me/XXFF555333" target="_blank" rel="noopener noreferrer">@XXFF555333</a>
                （不冒充任何被推广品牌官方客服）
              </p>
            </div>

            <div>
              <h3>核心导航集群</h3>
              <ul>
                <li><a href="/airports/">综合机场推荐</a></li>
                <li><a href="/brands/">34 家品牌数据库</a></li>
                <li><a href="/brands/guangsuyun/">光速云旗舰评测</a></li>
                <li><a href="/subscriptions/">Clash 订阅专题</a></li>
                <li><a href="/devices/">多设备使用场景</a></li>
                <li><a href="/plans/">套餐与价格研究</a></li>
                <li><a href="/network/">网络观测与线路</a></li>
                <li><a href="/network/evidence/">24 张实测证据库</a></li>
              </ul>
            </div>

            <div>
              <h3>知识库与决策工具</h3>
              <ul>
                <li><a href="/clients/">28 份客户端资料</a></li>
                <li><a href="/guides/">教程与故障排查</a></li>
                <li><a href="/risk/">风险与冲突台账</a></li>
                <li><a href="/tools/">12 款原创决策工具</a></li>
                <li><a href="/ai/">AI 工具库（45 份）</a></li>
                <li><a href="/ai/short-drama/">AI 短剧制作大全</a></li>
                <li><a href="/resources/">免费资源库（48 份）</a></li>
                <li><a href="/search/">站内全文搜索</a></li>
              </ul>
            </div>
          </div>

          <div class="sky-footer-bottom">
            <span>© 2026 clash订阅云（clashvergety.homes） · 含推广链接，通过链接注册可能为本站带来佣金。</span>
            <nav class="sky-footer-legal" aria-label="页脚合规与地图链接">
              <a href="/about/">关于本站</a>
              <a href="/about/privacy/">隐私声明</a>
              <a href="/about/terms/">使用条款</a>
              <a href="/about/disclaimer/">免责声明与纠错</a>
              <a href="/about/changelog/">更新记录</a>
              <a href="/sitemap/">HTML 网站地图</a>
              <a href="/sitemap.xml">XML Sitemap</a>
            </nav>
          </div>
        </div>
      </footer>
    </template>
  </Layout>
</template>
