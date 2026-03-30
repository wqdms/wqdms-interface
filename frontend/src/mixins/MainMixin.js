import axios from "axios";
import Interface from "@/models/interface";
export default {
    name: "MainMixin",
    data: () => ({
        API_URL: API_URL,
    }),
    computed: {
        $jwt() {
            return JSON.parse(localStorage.getItem("jwt"))
        }
    },
    methods: {
        $api(method, url, data = {}, params = {}) {
            let token = JSON.parse(localStorage.getItem("jwt"))
            let headers = {}
            if (token != "token-not-set") {
                headers = {
                    Authorization: "JWT " + token,
                }
            }
            return axios({
                method: method,
                url: this.API_URL + url,
                headers: headers,
                data: data,
                params: params ? params : { format: "json" }

            });
        },
        $login(user) {
            let url = "/api/jwt/"
            this.$api("POST", url, user).then(r => {
                console.log(user)
                localStorage.setItem("jwt", JSON.stringify(r.data.access))
                console.log("jwt", r)
                this.$router.push({ name: "home" })
                window.location.reload()
            }).catch(e => console.log(e))
        },
        $logout() {
            // let cook = { csrfmiddlewaretoken: cookieStore.get("csrftoken") }
            // this.$api("POST", "/admin/logout/", cook, null).then(r => {
            //     console.log(r)
            // }).catch(e => console.log(e))
            localStorage.setItem("jwt", JSON.stringify("token-not-set"))
            window.location.reload()

        },
    }
}