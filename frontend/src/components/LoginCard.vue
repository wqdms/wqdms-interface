<template>
  <div style="width:100%; margin-left:auto ;margin-right: auto;text-align: center;">

    <h1>Login</h1>
    <section style="width: fit-content; text-align: left; margin-left:auto ;margin-right: auto;">
      <article class="card" style="width: 400px;">
        Username: <br><br><input type="text" name="username" maxlength="100" autocapitalize="off" autocorrect="off"
          class="" id="id_username" required autofocus v-model="user.username">
        <br><br>
        Password:<br><br>
        <input v-model="user.password" type="password" name="password" maxlength="100" autocapitalize="off"
          autocorrect="off" id="id_password" required>
        <br>
        <br>
        <div style="text-align: center;">

          <button @click="$login(user)" style="border-width:2px; font-size: 54px; background-color: gray;"
            value="Log in" id="submit-id-submit" title="login">🚀</button>
        </div>

      </article>
    </section>
  </div>
</template>
<script>
  export default {
    name: "LoginCard",
    data: () => ({
      user: { username: null, password: null },

    }),
    mounted() {
      if (this.$jwt != "token-not-set") {
        this.$router.push({ name: "home" })
      }
    }
  }
</script>