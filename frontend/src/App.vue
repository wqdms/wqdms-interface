<script setup>
  import { RouterLink, RouterView } from 'vue-router'
  import Sidebar from '@/components/Sidebar.vue'
</script>

<template>
  <div data-sidebar-layout>
    <nav data-topnav style="background-color: #417690; height: 49px;">
      <button id="menu" data-sidebar-toggle aria-label="Toggle menu" class="outline">☰</button>
      <span style="width: 100%; font-size: x-large; margin-left: 24px; margin-top: 0; color: white"><a href="/">
          WQDMS
        </a>
      </span>

    </nav>
    <Sidebar></Sidebar>
    <section>
      <div style="margin-top: 60px; margin-left: 16px;margin-right: 16px;">
        <RouterView />
      </div>
    </section>
  </div>
</template>

<style scoped>
  /* nav {
    width: 100%;
    font-size: 12px;
    text-align: center;
  } */

  /* header {
  line-height: 1.5;
  max-height: 100vh;
}

.logo {
  display: block;
  margin: 0 auto 2rem;
}



nav a.router-link-exact-active {
  color: var(--color-text);
}

nav a.router-link-exact-active:hover {
  background-color: transparent;
}

nav a {
  display: inline-block;
  padding: 0 1rem;
  border-left: 1px solid var(--color-border);
}

nav a:first-of-type {
  border: 0;
}

@media (min-width: 1024px) {
  header {
    display: flex;
    place-items: center;
    padding-right: calc(var(--section-gap) / 2);
  }

  .logo {
    margin: 0 2rem 0 0;
  }

  header .wrapper {
    display: flex;
    place-items: flex-start;
    flex-wrap: wrap;
  }

  nav {
    text-align: left;
    margin-left: -1rem;
    font-size: 1rem;

    padding: 1rem 0;
    margin-top: 1rem;
  }
} */
</style>