import { Model } from 'pinia-orm'
import { useRepo } from "pinia-orm";

export default class Interface extends Model {
    static entity = 'interfaces'
    static fields() {
        return {
            id: this.uid(),
            apiUrl: this.attr(''),
            response: this.attr(''),
            request: this.attr(''),
            update: this.attr(true),
            selected: this.attr(true),
        }
    }
    static useRepo() {
        return useRepo(this)
    }
}