FROM node:18-alpine

WORKDIR /home/team/shared

COPY package.json .
RUN npm install

COPY . .

EXPOSE 5000

CMD ["node", "server.js"]