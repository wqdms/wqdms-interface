<template>
    <aside data-sidebar>
        <nav>
            <div style="margin: 16px;">
                <RouterLink style="margin-bottom: 8px;" to="/ui">Home</RouterLink>
                <RouterLink to="/ui/about">About</RouterLink>
            </div>
            <details open>
                <summary>Interface</summary>
                <label>
                    <a href="http://localhost:8001/lab?" target="_blank" class="vertical-align: middle;">
                        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="25" viewBox="0 0 39 51"
                            data-icon="ui-components:jupyter" data-icon-id="3c89d281-a6b0-4772-aaca-5cc53cb6212f"
                            aria-hidden="true">
                            <path fill="#F37726"
                                d="M20.005 38.114c-7.85 0-14.706-2.876-18.265-7.134a19.5 19.5 0 0 0 7.069 9.473 19.24 19.24 0 0 0 11.2 3.6c4.013 0 7.927-1.258 11.2-3.6a19.5 19.5 0 0 0 7.069-9.473c-3.567 4.258-10.423 7.134-18.273 7.134m-.002-27.694c7.85 0 14.706 2.876 18.265 7.133a19.5 19.5 0 0 0-7.069-9.473A19.24 19.24 0 0 0 20 4.48a19.24 19.24 0 0 0-11.2 3.6 19.5 19.5 0 0 0-7.069 9.473c3.567-4.248 10.423-7.134 18.273-7.134"
                                class="jp-jupyter-icon-color"></path>
                            <path fill="#616161"
                                d="M37.194 3.154a3 3 0 0 1-.426 1.672 2.96 2.96 0 0 1-1.275 1.153 2.93 2.93 0 0 1-3.238-.505 3 3 0 0 1-.776-3.21c.2-.553.558-1.033 1.029-1.38a2.93 2.93 0 0 1 3.733.209c.576.532.919 1.274.953 2.061M9.228 46.393a3.77 3.77 0 0 1-.536 2.11 3.73 3.73 0 0 1-1.608 1.452 3.69 3.69 0 0 1-4.082-.638 3.75 3.75 0 0 1-1.097-1.875 3.8 3.8 0 0 1 .122-2.173 3.74 3.74 0 0 1 1.299-1.739 3.696 3.696 0 0 1 4.704.268 3.76 3.76 0 0 1 1.198 2.595M2.635 9.456a2.17 2.17 0 0 1-1.227-.318 2.2 2.2 0 0 1-.845-.951A2.22 2.22 0 0 1 .935 5.77a2.16 2.16 0 0 1 2.356-.577c.405.15.757.418 1.011.77a2.21 2.21 0 0 1-.156 2.783 2.17 2.17 0 0 1-1.511.71"
                                class="jp-icon3"></path>
                        </svg>

                        Code Lab

                    </a>
                </label>
                <label>
                    <a :href="API_URL+'/admin'" target="_blank">
                        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="25" viewBox="0 0 39 51"
                            data-icon="ui-components:django" data-icon-id="3c89d281-a6b0-4772-aaca-5cc53cb621"
                            aria-hidden="true">
                            <path fill="rgb(30,111,111)"
                                d="M20.005 38.114c-7.85 0-14.706-2.876-18.265-7.134a19.5 19.5 0 0 0 7.069 9.473 19.24 19.24 0 0 0 11.2 3.6c4.013 0 7.927-1.258 11.2-3.6a19.5 19.5 0 0 0 7.069-9.473c-3.567 4.258-10.423 7.134-18.273 7.134m-.002-27.694c7.85 0 14.706 2.876 18.265 7.133a19.5 19.5 0 0 0-7.069-9.473A19.24 19.24 0 0 0 20 4.48a19.24 19.24 0 0 0-11.2 3.6 19.5 19.5 0 0 0-7.069 9.473c3.567-4.248 10.423-7.134 18.273-7.134"
                                class="jp-jupyter-icon-color"></path>
                            <path fill="#616161"
                                d="M37.194 3.154a3 3 0 0 1-.426 1.672 2.96 2.96 0 0 1-1.275 1.153 2.93 2.93 0 0 1-3.238-.505 3 3 0 0 1-.776-3.21c.2-.553.558-1.033 1.029-1.38a2.93 2.93 0 0 1 3.733.209c.576.532.919 1.274.953 2.061M9.228 46.393a3.77 3.77 0 0 1-.536 2.11 3.73 3.73 0 0 1-1.608 1.452 3.69 3.69 0 0 1-4.082-.638 3.75 3.75 0 0 1-1.097-1.875 3.8 3.8 0 0 1 .122-2.173 3.74 3.74 0 0 1 1.299-1.739 3.696 3.696 0 0 1 4.704.268 3.76 3.76 0 0 1 1.198 2.595M2.635 9.456a2.17 2.17 0 0 1-1.227-.318 2.2 2.2 0 0 1-.845-.951A2.22 2.22 0 0 1 .935 5.77a2.16 2.16 0 0 1 2.356-.577c.405.15.757.418 1.011.77a2.21 2.21 0 0 1-.156 2.783 2.17 2.17 0 0 1-1.511.71"
                                class="jp-icon3"></path>
                        </svg>

                        Admin
                    </a>
                </label>
                <label>
                    <a class="" v-if="$jwt == 'token-not-set'" @click="$router.push({name:'login'})">Login</a>
                    <a v-else @click="$logout">Logout</a>
                </label>
            </details>
            <details>
                <summary>Settings</summary>
                <label style="color: grey; font-size: small;">
                    <input title="Theme" id="dark-mode-toggle" type="checkbox" role="switch" @change="toggleTheme()">
                    Theme
                </label>
            </details>
        </nav>
    </aside>
</template>
<script>
    export default {
        name: "Sidebar",
        methods: {
            toggleTheme() {
                let body = document.getElementsByTagName("body");
                let theme = body[0].attributes[0].nodeValue == "dark" ? "light" : "dark";
                body[0].attributes[0].nodeValue = theme;
                localStorage.setItem('theme', theme);
            }

        },
        mounted() {
            document.addEventListener('DOMContentLoaded', () => {

                let jwt = localStorage.getItem('jwt') || "token-not-set";
                if (jwt == "token-not-set") {
                    JSON.stringify("token-not-set");
                    console.log("not authenticated", jwt);
                }

                let theme = localStorage.getItem('theme') || "dark";
                let body = document.getElementsByTagName("body");
                body[0].attributes[0].nodeValue = theme;
                let dark = document.getElementById("dark-mode-toggle");
                dark.checked = theme == "dark" ? true : false;
                console.log("started", dark);

            })
        }
    }


</script>