
FROM nginx:alpine
WORKDIR dataanalistic.html/usr/share/nginx/html
COPY . .
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]