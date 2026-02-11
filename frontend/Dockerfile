# --------------------------
# Stage 1: Build
# --------------------------
FROM node:20-alpine AS builder

WORKDIR /app

# Upgrade npm to avoid network issues
RUN npm install -g npm@11

# Copy dependencies and install
COPY package*.json ./
RUN npm install

# Copy source code
COPY . .

# Build Next.js app
RUN npm run build

# --------------------------
# Stage 2: Production
# --------------------------
FROM node:20-alpine

WORKDIR /app

# Copy production-ready files
COPY --from=builder /app/package*.json ./
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/public ./public
COPY --from=builder /app/next.config.js ./

# Expose port
EXPOSE 3000

# Start Next.js in production and bind to 0.0.0.0
CMD ["npx", "next", "start", "-p", "3000", "-H", "0.0.0.0"]
