<template>
    <div class="ct">
        <h1>Panel Collection</h1>
        <article v-for="(el,k) in options" class='card element' :key="'pc-'+k">
            <h3> 📑 {{ el.title }}</h3>
            <p>{{ el.description }}</p>
            <ul>
                <li v-for="bullet in el.bullets">
                    <p>{{ bullet }}</p>
                </li>
            </ul>
            <footer style="padding-top: 16px;">
                <button class="btn-outline">add</button>
                <span style="margin-right: 16px;"> </span>
                <button class="btn-outline">remove</button>
            </footer>
        </article>
    </div>
</template>

<script>
    export default {
        name: 'LandingPage',
        components: {},
        mixins: [],
        props: { apiUrl: String },
        data: () => ({
            options: [
                {
                    "title": "Reports",
                    "description": "Manage water quality reports and Datasets.",
                    "bullets": ["SDG 6.3.2: National", "SDG 6.3.2: District", "SDG 6.3.2: Waterbody", "SDG 6.3.2: Basin", "Custom"]
                },
                {
                    "title": "Geodata",
                    "description": "Manage GIS.",
                    "bullets": ["HybasBASINS", "HybasLAKES", "HybasRIVERS", "Layers"]
                },
                {
                    "title": "Sensorthings",
                    "description": "Manage endpoints and database operations.",
                    "bullets": ["Schema", "Frost API"]
                },
                {
                    "title": "Semantic",
                    "description": "Enable ontology and create tripple based relations and rdf graphs.",
                    "bullets": ["Graph", "Vocabulary"]
                },
                {
                    "title": "Data Processing",
                    "description": "Manage dataset serialization, validation and use custom scripting.",
                    "bullets": ["Uploads", "Datasets", "Lab"]
                },
                {
                    "title": "Panel Collection",
                    "description": "Edit or create Panels.",
                    "bullets": ["Admin", "User Specific"]
                }
            ]
        }),
        computed: {},
        methods: {},
        mounted() { },
        created() { }
    }
</script>
<style>
    .btn-outline {
        background-color: transparent;
        color: gray;
        border: solid 1px;
        border-color: hsla(160, 100%, 37%, 0.2);
    }

    .ct {
        display: inline-block;
    }

    .element {
        width: 300px;
        vertical-align: top;
        margin-right: 32px;
        margin-bottom: 16px;
        margin-top: 16px;
        display: inline-block;
    }
</style>