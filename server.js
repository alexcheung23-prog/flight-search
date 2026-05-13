const http = require('http');
const fs = require('fs');
const path = require('path');
const url = require('url');

const FLIGHTS = [
    { id: "1", airline: "Global Airways", origin: "JFK", destination: "LHR", departure_date: "2026-06-01", price: 450, currency: "USD", duration: "7h 15m" },
    { id: "2", airline: "SkyHigh Airlines", origin: "LAX", destination: "NRT", departure_date: "2026-06-05", price: 850, currency: "USD", duration: "11h 30m" },
    { id: "3", airline: "EuroConnect", origin: "LHR", destination: "CDG", departure_date: "2026-06-10", price: 120, currency: "USD", duration: "1h 15m" },
    { id: "4", airline: "Atlantic Air", origin: "JFK", destination: "LAX", departure_date: "2026-06-02", price: 189, currency: "USD", duration: "5h 30m" },
    { id: "5", airline: "Pacific Wings", origin: "SFO", destination: "LAX", departure_date: "2026-06-03", price: 59, currency: "USD", duration: "1h 25m" },
    { id: "6", airline: "Norse Atlantic", origin: "JFK", destination: "LHR", departure_date: "2026-06-15", price: 299, currency: "USD", duration: "7h 00m" },
    { id: "7", airline: "AirAsia X", origin: "LAX", destination: "NRT", departure_date: "2026-06-20", price: 399, currency: "USD", duration: "11h 00m" },
    { id: "8", airline: "Volaris", origin: "LAX", destination: "MEX", departure_date: "2026-06-12", price: 129, currency: "USD", duration: "3h 30m" },
    { id: "9", airline: "JetBlue", origin: "BOS", destination: "MIA", departure_date: "2026-06-08", price: 99, currency: "USD", duration: "3h 45m" },
    { id: "10", airline: "Spirit", origin: "JFK", destination: "MIA", departure_date: "2026-06-18", price: 79, currency: "USD", duration: "3h 15m" },
    { id: "11", airline: "United", origin: "ORD", destination: "DEN", departure_date: "2026-06-06", price: 89, currency: "USD", duration: "2h 30m" },
    { id: "12", airline: "Southwest", origin: "MDW", destination: "LAS", departure_date: "2026-06-09", price: 49, currency: "USD", duration: "3h 50m" },
];

const MIME_TYPES = {
    '.html': 'text/html',
    '.js': 'application/javascript',
    '.css': 'text/css',
    '.json': 'application/json',
    '.png': 'image/png',
    '.jpg': 'image/jpeg',
};

const server = http.createServer((req, res) => {
    const parsedUrl = url.parse(req.url, true);
    const pathname = parsedUrl.pathname;

    // CORS headers
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

    if (req.method === 'OPTIONS') {
        res.writeHead(200);
        res.end();
        return;
    }

    // API Routes
    if (pathname === '/api/search') {
        const { origin, destination } = parsedUrl.query;
        let results = FLIGHTS;

        if (origin) {
            results = results.filter(f => f.origin.toUpperCase() === origin.toUpperCase());
        }
        if (destination) {
            results = results.filter(f => f.destination.toUpperCase() === destination.toUpperCase());
        }

        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ status: 'success', data: results, source: 'api' }));
        return;
    }

    if (pathname === '/api/health') {
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ status: 'ok' }));
        return;
    }

    if (pathname === '/api/flights') {
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ status: 'success', data: FLIGHTS }));
        return;
    }

    // Serve static files
    let filePath = pathname === '/' ? '/flight_search_web.html' : pathname;
    filePath = path.join('/home/team/shared', filePath);

    const ext = path.extname(filePath);
    const contentType = MIME_TYPES[ext] || 'text/plain';

    fs.readFile(filePath, (err, content) => {
        if (err) {
            if (err.code === 'ENOENT') {
                res.writeHead(404);
                res.end('File not found');
            } else {
                res.writeHead(500);
                res.end('Server error');
            }
        } else {
            res.writeHead(200, { 'Content-Type': contentType });
            res.end(content);
        }
    });
});

const PORT = 5000;
server.listen(PORT, '0.0.0.0', () => {
    console.log(`🚀 Flight Search App running at http://localhost:${PORT}`);
    console.log(`   API: http://localhost:${PORT}/api/search?origin=JFK&destination=LHR`);
});