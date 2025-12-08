FROM node:20-alpine

WORKDIR /app

COPY package*.json ./
COPY client/package*.json ./client/
COPY server/package*.json ./server/

RUN npm install
RUN npm run install --prefix client
RUN npm run install --prefix server

COPY . .

RUN npm run build --prefix client

EXPOSE 3000

CMD ["npm", "run", "start", "--prefix", "server"]
