<template>
  <div>
    <LandingPage></LandingPage>

  </div>
</template>
<script>
  import LandingPage from '@/components/LandingPage.vue';
  export default {
    components: { LandingPage },
    name: "HomeView",
    data: () => ({
      response: null,
      tabSelected: {}
    }),
    mounted() {
      // this.$api("GET", "/ui", null, { format: "json", limit: 10 }).then(r => {
      //   this.response = r && r.data && r.data.results
      //   console.log("API", r)
      // }).catch(e => console.log(e))
    },
    computed: {
    },
    methods: {

    }
  }
</script>
<style>
  .panel {
    padding-bottom: 16px;
    padding-top: 16px;
  }

  .plot {
    transform: scale(1.4);
  }

  .collection {
    border: 1px solid hsla(160, 100%, 37%, 1);
    border-radius: 0px;
    border-left: none;
    border-right: none;
    padding: 32px;
    padding-top: 32px;
    padding-bottom: 8px;
    margin-right: 32px;
    margin-bottom: 32px;
  }

  .fc {
    width: fit-content;

  }

  .article {
    margin-bottom: 16px;
    margin-right: 16px;
  }

  .inline {
    display: inline-block;
    position: relative;

  }

  .vt {
    vertical-align: top;
  }

  .ma {
    margin-bottom: 8px;
    padding-bottom: 8px;
  }

  .tab-btn {
    border: 1px solid hsla(160, 100%, 37%, 1);
    background-color: none;
    background: none;
    font-size: small;
    color: grey;
  }

  /* Style the buttons that are used to open the tab content */
  .tab button {
    background-color: inherit;
    float: left;
    border: none;
    outline: none;
    cursor: pointer;
    padding: 14px 16px;
    transition: 0.3s;
  }

  /* Change background color of buttons on hover */
  .tab button:hover {
    background-color: #ddd;
  }

  /* Create an active/current tablink class */
  .tab button.active {
    background-color: #ccc;
  }

  /* Style the tab content */
  .tabcontent {
    display: none;
    padding: 6px 12px;
    border: 1px solid #ccc;
    border-top: none;
  }
</style>