FROM node:22-alpine AS build
WORKDIR /workspace
COPY package.json ./
COPY scripts/build.mjs ./scripts/build.mjs
COPY public ./public
RUN node scripts/build.mjs

FROM nginxinc/nginx-unprivileged:1.28-alpine
COPY --chown=101:101 --chmod=644 nginx.conf /etc/nginx/nginx.conf
COPY --from=build --chown=101:101 /workspace/dist /usr/share/nginx/html
EXPOSE 8080
USER 101
CMD ["nginx", "-g", "daemon off;"]
