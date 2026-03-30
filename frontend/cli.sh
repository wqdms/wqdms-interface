cmd_build_copy_dist_to_backend(){
    # in frontend container
    rm -drf /app/src/wqdms/static/assets/spa
    rm -drf /app/dist
    cd /app && yarn build
    # cp -r /app/dist/static/assets/. /backend/static/assets/.
    # cp -r /app/dist/index.html /backend/templates/dashboard/index.html
}