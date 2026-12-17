import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import Layout from './Layout.vue'
import './style.css'

import AffiliateButton from './components/AffiliateButton.vue'
import BrandDirectory from './components/BrandDirectory.vue'
import ClientDirectory from './components/ClientDirectory.vue'
import DecisionToolsSuite from './components/DecisionToolsSuite.vue'
import ExtendedKnowledgeHub from './components/ExtendedKnowledgeHub.vue'
import HomeDashboard from './components/HomeDashboard.vue'
import NetworkCloudGraph from './components/NetworkCloudGraph.vue'
import ObservatoryCharts from './components/ObservatoryCharts.vue'
import PagefindSearch from './components/PagefindSearch.vue'

export default {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    app.component('AffiliateButton', AffiliateButton)
    app.component('BrandDirectory', BrandDirectory)
    app.component('ClientDirectory', ClientDirectory)
    app.component('DecisionToolsSuite', DecisionToolsSuite)
    app.component('ExtendedKnowledgeHub', ExtendedKnowledgeHub)
    app.component('HomeDashboard', HomeDashboard)
    app.component('NetworkCloudGraph', NetworkCloudGraph)
    app.component('ObservatoryCharts', ObservatoryCharts)
    app.component('PagefindSearch', PagefindSearch)
  },
} satisfies Theme
