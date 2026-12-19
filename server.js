const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = process.env.PORT || 8080;
const AI_PORT = process.env.AI_PORT || 3001;
const AI_HOST = process.env.AI_HOST || '127.0.0.1';
const FILE_PATH = path.join(__dirname, 'index.html');
const SOLANA_WEB3_PATH = path.join(__dirname, 'node_modules', '@solana', 'web3.js', 'lib', 'index.iife.min.js');

const server = http.createServer((req, res) => {
  // Serve local @solana/web3.js bundle (faster & reliable)
  if (req.url === '/vendor/solana-web3.min.js') {
    fs.readFile(SOLANA_WEB3_PATH, (err, content) => {
      if (err) {
        res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
        res.end('solana-web3.min.js not found');
        return;
      }
      res.writeHead(200, {
        'Content-Type': 'application/javascript; charset=utf-8',
        'Cache-Control': 'public, max-age=86400',
        'X-Content-Type-Options': 'nosniff',
      });
      res.end(content);
    });
    return;
  }

  // Proxy semua request /api/* ke server AI & Realtime Ledger (http://127.0.0.1:3001)
  if (req.url && req.url.startsWith('/api')) {
    const proxyReq = http.request(
      {
        hostname: AI_HOST,
        port: AI_PORT,
        path: req.url,
        method: req.method,
        headers: {
          ...req.headers,
          host: `${AI_HOST}:${AI_PORT}`,
        },
      },
      (proxyRes) => {
        res.writeHead(proxyRes.statusCode || 500, proxyRes.headers);
        proxyRes.pipe(res, { end: true });
      }
    );

    if (req.url.startsWith('/api/ledger/stream')) {
      req.setTimeout(0);
      res.setTimeout(0);
      proxyReq.setTimeout(0);
    }

    proxyReq.on('error', () => {
      if (!res.headersSent) {
        res.writeHead(502, { 'Content-Type': 'text/plain; charset=utf-8' });
      }
      res.end('Server backend belum jalan? Cek terminal npm run server.');
    });

    res.on('close', () => {
      if (!res.writableEnded) {
        proxyReq.destroy();
      }
    });

    req.pipe(proxyReq, { end: true });
    return;
  }

  // Always serve index.html for all routes or root
  fs.readFile(FILE_PATH, (err, content) => {
    if (err) {
      res.writeHead(500, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('Error reading index.html');
      return;
    }
    res.writeHead(200, { 
      'Content-Type': 'text/html; charset=utf-8',
      'Cache-Control': 'no-cache',
      'X-Content-Type-Options': 'nosniff',
      'X-Frame-Options': 'DENY',
      'Referrer-Policy': 'no-referrer'
    });
    res.end(content);
  });
});

server.listen(PORT, '0.0.0.0', () => {
  console.log(`=======================================================`);
  console.log(` GrantTrace Web Server Aktif`);
  console.log(` Local:   http://localhost:${PORT}`);
  console.log(` AI Proxy -> http://${AI_HOST}:${AI_PORT}/api/*`);
  console.log(` File:    ${FILE_PATH}`);
  console.log(`=======================================================`);
});
