<?php
/*
 * Subh Sneh Private ITI: read-only MCP server (Model Context Protocol, Streamable HTTP transport).
 *
 *   Endpoint:     https://subhsnehiti.com/mcp   (.htaccess rewrites /mcp to this file)
 *   Server card:  https://subhsnehiti.com/mcp/server-card  and  /.well-known/mcp/server-card.json
 *
 * One endpoint speaks both MCP eras:
 *   - modern (2026-07-28): stateless; every request carries its protocol version in params._meta
 *     and in the MCP-Protocol-Version header; server/discover; no initialize handshake
 *   - legacy (2025-03-26 to 2025-11-25): initialize handshake; this server never creates sessions
 *
 * Facts come from mcp-data.json (built from the website pages by _src/make_mcp.py) and the notice
 * board from data/notices.csv. The server only reads those two files: it writes nothing, calls no
 * other service and keeps nothing about the people who use it.
 *
 * _src/make_mcp.py copies the identity and protocol versions below into the server card.
 * Written for PHP 7.4 and later.
 */

const SERVER_NAME = 'com.subhsnehiti/institute';
const SERVER_TITLE = 'Subh Sneh Private ITI, Kanpur';
const SERVER_VERSION = '1.0.0';
const SERVER_DESCRIPTION = 'Facts about Subh Sneh Private ITI, Kanpur: trades, admission, FAQs, notices and contact.';
const MODERN_VERSIONS = ['2026-07-28'];
const LEGACY_VERSIONS = ['2025-11-25', '2025-06-18', '2025-03-26'];

const SITE_URL = 'https://subhsnehiti.com/';
const PHONE = '8840315353';
const MAX_BODY_BYTES = 65536;
const CACHE_TTL_MS = 3600000;
const INSTRUCTIONS = 'Read-only facts about Subh Sneh Private ITI, a private ITI (Industrial Training Institute) in Govind Nagar, '
    . 'Kanpur, Uttar Pradesh, India. Use get_institute_info for recognition, contact and location, list_trades for courses '
    . 'and seats, get_admission_info for admission, fees and scholarship, search_faq for any other question (English or '
    . 'Hindi) and get_latest_notices for the notice board. Fees change every year, so suggest confirming on 8840315353 '
    . 'before paying.';

const ERR_PARSE = -32700;
const ERR_INVALID_REQUEST = -32600;
const ERR_METHOD_NOT_FOUND = -32601;
const ERR_INVALID_PARAMS = -32602;
const ERR_INTERNAL = -32603;
const ERR_HEADER_MISMATCH = -32020;
const ERR_UNSUPPORTED_VERSION = -32022;

ini_set('display_errors', '0');

if (!defined('MCP_NO_MAIN')) { // a test script defines MCP_NO_MAIN and calls mcp_handle() itself
    mcp_main();
}

function mcp_main()
{
    if (function_exists('header_remove')) {
        header_remove('X-Powered-By');
    }
    try {
        $method = strtoupper((string) ($_SERVER['REQUEST_METHOD'] ?? 'GET'));
        $path = (string) parse_url((string) ($_SERVER['REQUEST_URI'] ?? '/'), PHP_URL_PATH);
        if (substr($path, -12) === '/server-card') {
            $res = mcp_server_card($method);
        } else {
            $body = '';
            if ($method === 'POST') {
                $raw = file_get_contents('php://input', false, null, 0, MAX_BODY_BYTES + 1);
                $body = is_string($raw) ? $raw : '';
            }
            $res = mcp_handle($method, mcp_request_headers(), $body);
        }
    } catch (Throwable $e) {
        $res = mcp_json(500, mcp_base_headers(), mcp_error(null, ERR_INTERNAL, 'Internal error'));
    }
    http_response_code($res[0]);
    foreach ($res[1] as $name => $value) {
        header($name . ': ' . $value);
    }
    echo $res[2];
}

/** Request headers with lower-case names. */
function mcp_request_headers()
{
    $h = [];
    foreach ($_SERVER as $key => $value) {
        if (is_string($key) && strncmp($key, 'HTTP_', 5) === 0) {
            $h[strtolower(str_replace('_', '-', substr($key, 5)))] = trim((string) $value);
        }
    }
    if (isset($_SERVER['CONTENT_TYPE'])) {
        $h['content-type'] = (string) $_SERVER['CONTENT_TYPE'];
    }
    return $h;
}

/** GET /mcp/server-card: the Server Card at the location MCP reserves for it, with its own media type. */
function mcp_server_card($httpMethod)
{
    $headers = [
        'Access-Control-Allow-Origin' => '*',
        'Access-Control-Allow-Methods' => 'GET',
        'Access-Control-Allow-Headers' => 'Content-Type',
        'X-Content-Type-Options' => 'nosniff',
    ];
    if ($httpMethod === 'OPTIONS') {
        return [204, $headers, ''];
    }
    if ($httpMethod !== 'GET' && $httpMethod !== 'HEAD') {
        return mcp_json(405, $headers + ['Allow' => 'GET'], ['message' => 'Use GET to read the server card.']);
    }
    $card = @file_get_contents(__DIR__ . '/.well-known/mcp/server-card.json');
    if (!is_string($card) || $card === '') {
        return mcp_json(404, $headers + ['Cache-Control' => 'no-store'], ['message' => 'Server card not found.']);
    }
    return [200, $headers + ['Content-Type' => 'application/mcp-server-card+json', 'Cache-Control' => 'public, max-age=3600'], $card];
}

function mcp_base_headers()
{
    return [
        'Access-Control-Allow-Origin' => '*',
        'Access-Control-Expose-Headers' => 'MCP-Protocol-Version',
        'Cache-Control' => 'no-store',
        'X-Content-Type-Options' => 'nosniff',
        'X-Robots-Tag' => 'noindex',
    ];
}

/**
 * Handles one HTTP request.
 * @return array [status, headers, body]
 */
function mcp_handle($httpMethod, array $h, $body)
{
    $base = mcp_base_headers();
    // Public, read-only data and no cookies: any well-formed origin may call this server.
    if (isset($h['origin']) && !mcp_valid_origin($h['origin'])) {
        return mcp_json(403, $base, mcp_error(null, ERR_INVALID_REQUEST, 'Invalid Origin header'));
    }
    if ($httpMethod === 'OPTIONS') {
        return [204, $base + [
            'Access-Control-Allow-Methods' => 'POST, OPTIONS',
            'Access-Control-Allow-Headers' => 'Content-Type, Accept, Authorization, MCP-Protocol-Version, Mcp-Method, Mcp-Name, Mcp-Session-Id, Last-Event-ID',
            'Access-Control-Max-Age' => '86400',
        ], ''];
    }
    if ($httpMethod !== 'POST') {
        // No server-to-client stream (GET) and no sessions to end (DELETE).
        return mcp_json(405, $base + ['Allow' => 'POST, OPTIONS'], [
            'message' => 'This is the MCP server of Subh Sneh Private ITI (Streamable HTTP). Send JSON-RPC requests with POST.',
            'serverCard' => SITE_URL . 'mcp/server-card',
            'website' => SITE_URL,
        ]);
    }
    if (strlen($body) > MAX_BODY_BYTES) {
        return mcp_json(413, $base, mcp_error(null, ERR_INVALID_REQUEST, 'Request body is too large'));
    }
    $msg = json_decode($body, true, 64);
    if (json_last_error() !== JSON_ERROR_NONE) {
        return mcp_json(400, $base, mcp_error(null, ERR_PARSE, 'Parse error'));
    }
    if (!is_array($msg) || $msg === []) {
        return mcp_json(400, $base, mcp_error(null, ERR_INVALID_REQUEST, 'Invalid Request'));
    }
    if (mcp_is_list($msg)) {
        return mcp_batch($msg, $h, $base);
    }
    $r = mcp_message($msg, $h);
    return $r[1] === null ? [$r[0], $base, ''] : mcp_json($r[0], $base, $r[1]);
}

/** JSON-RPC batches existed only in protocol version 2025-03-26. */
function mcp_batch(array $list, array $h, array $base)
{
    $out = [];
    foreach ($list as $item) {
        if (!is_array($item) || $item === [] || mcp_is_list($item)) {
            $out[] = mcp_error(null, ERR_INVALID_REQUEST, 'Invalid Request');
            continue;
        }
        $r = mcp_message($item, $h);
        if ($r[1] !== null) {
            $out[] = $r[1];
        }
    }
    return $out === [] ? [202, $base, ''] : mcp_json(200, $base, $out);
}

/**
 * Handles one JSON-RPC message.
 * @return array [HTTP status, response payload or null when there is nothing to send]
 */
function mcp_message(array $msg, array $h)
{
    $hasId = array_key_exists('id', $msg);
    $id = $hasId ? $msg['id'] : null;
    if ($hasId && !is_string($id) && !is_int($id) && !is_float($id)) {
        return [400, mcp_error(null, ERR_INVALID_REQUEST, 'Invalid Request: id must be a string or a number')];
    }
    if (($msg['jsonrpc'] ?? null) !== '2.0') {
        return [400, mcp_error($id, ERR_INVALID_REQUEST, 'Invalid Request: jsonrpc must be "2.0"')];
    }
    if (!array_key_exists('method', $msg)) {
        if (array_key_exists('result', $msg) || array_key_exists('error', $msg)) {
            return [202, null]; // a response from the client: this server never sends requests, so nothing to do
        }
        return [400, mcp_error($id, ERR_INVALID_REQUEST, 'Invalid Request')];
    }
    $method = $msg['method'];
    if (!is_string($method) || $method === '') {
        return [400, mcp_error($id, ERR_INVALID_REQUEST, 'Invalid Request: method must be a string')];
    }
    $params = array_key_exists('params', $msg) ? $msg['params'] : [];
    if (!is_array($params)) {
        return [400, mcp_error($id, ERR_INVALID_REQUEST, 'Invalid Request: params must be an object')];
    }
    $meta = (isset($params['_meta']) && is_array($params['_meta'])) ? $params['_meta'] : [];
    if (array_key_exists('io.modelcontextprotocol/protocolVersion', $meta)) {
        $version = $meta['io.modelcontextprotocol/protocolVersion'];
        if (!is_string($version)) {
            return [400, mcp_error($id, ERR_INVALID_PARAMS, 'Invalid params: io.modelcontextprotocol/protocolVersion must be a string')];
        }
        if (!in_array($version, LEGACY_VERSIONS, true)) {
            return mcp_modern($hasId, $id, $method, $params, $version, $h);
        }
    }
    return mcp_legacy($hasId, $id, $method, $params, $h);
}

/** Protocol version 2026-07-28: per-request metadata, mirrored headers, server/discover. */
function mcp_modern($hasId, $id, $method, array $params, $version, array $h)
{
    $hv = $h['mcp-protocol-version'] ?? '';
    if ($hv === '') {
        return [400, mcp_error($id, ERR_HEADER_MISMATCH, 'Header mismatch: the MCP-Protocol-Version header is missing')];
    }
    if ($hv !== $version) {
        return [400, mcp_error($id, ERR_HEADER_MISMATCH, 'Header mismatch: MCP-Protocol-Version header value ' . mcp_quote($hv)
            . ' does not match body value ' . mcp_quote($version))];
    }
    if (!in_array($version, MODERN_VERSIONS, true)) {
        return [400, mcp_unsupported($id, $version)];
    }
    $hm = $h['mcp-method'] ?? '';
    if ($hm === '') {
        return [400, mcp_error($id, ERR_HEADER_MISMATCH, 'Header mismatch: the Mcp-Method header is missing')];
    }
    if ($hm !== $method) {
        return [400, mcp_error($id, ERR_HEADER_MISMATCH, 'Header mismatch: Mcp-Method header value ' . mcp_quote($hm)
            . ' does not match body value ' . mcp_quote($method))];
    }
    $nameField = ['tools/call' => 'name', 'prompts/get' => 'name', 'resources/read' => 'uri'];
    if (isset($nameField[$method])) {
        $field = $nameField[$method];
        $hn = $h['mcp-name'] ?? '';
        if ($hn === '') {
            return [400, mcp_error($id, ERR_HEADER_MISMATCH, 'Header mismatch: the Mcp-Name header is missing')];
        }
        $decoded = mcp_header_value($hn);
        $bodyValue = $params[$field] ?? null;
        if ($decoded === null || !is_string($bodyValue) || $decoded !== $bodyValue) {
            return [400, mcp_error($id, ERR_HEADER_MISMATCH, 'Header mismatch: the Mcp-Name header does not match params.' . $field)];
        }
    }
    if (!$hasId) {
        return [202, null]; // this revision defines no client notifications over HTTP; accept and ignore
    }
    switch ($method) {
        case 'server/discover':
            $result = mcp_discover_result();
            break;
        case 'tools/list':
            $result = ['tools' => mcp_tools(), 'ttlMs' => CACHE_TTL_MS, 'cacheScope' => 'public'];
            break;
        case 'tools/call':
            $call = mcp_call_tool($params);
            if (isset($call['error'])) {
                return [200, mcp_error($id, $call['error'][0], $call['error'][1])];
            }
            $result = $call['result'];
            break;
        default:
            return [404, mcp_error($id, ERR_METHOD_NOT_FOUND, 'Method not found: ' . mcp_clip($method, 100))];
    }
    $result['resultType'] = 'complete';
    $result['_meta'] = ['io.modelcontextprotocol/serverInfo' => mcp_server_info(true)];
    return [200, ['jsonrpc' => '2.0', 'id' => $id, 'result' => $result]];
}

/** Protocol versions 2025-03-26 to 2025-11-25: initialize handshake, no sessions. */
function mcp_legacy($hasId, $id, $method, array $params, array $h)
{
    $hv = $h['mcp-protocol-version'] ?? '';
    if ($hv !== '' && $method !== 'initialize' && !in_array($hv, LEGACY_VERSIONS, true)) {
        if (in_array($hv, MODERN_VERSIONS, true)) {
            return [400, mcp_error($id, ERR_HEADER_MISMATCH, 'Header mismatch: MCP-Protocol-Version is ' . mcp_quote($hv)
                . ' but params._meta has no io.modelcontextprotocol/protocolVersion')];
        }
        return [400, mcp_unsupported($id, $hv)];
    }
    if (!$hasId) {
        return [202, null]; // notifications/initialized, notifications/cancelled and other notifications
    }
    switch ($method) {
        case 'initialize':
            $asked = $params['protocolVersion'] ?? null;
            $version = (is_string($asked) && in_array($asked, LEGACY_VERSIONS, true)) ? $asked : LEGACY_VERSIONS[0];
            $result = [
                'protocolVersion' => $version,
                'capabilities' => ['tools' => ['listChanged' => false]],
                'serverInfo' => mcp_server_info($version !== '2025-03-26'),
                'instructions' => INSTRUCTIONS,
            ];
            break;
        case 'ping':
            $result = new stdClass();
            break;
        case 'server/discover':
            $result = mcp_discover_result();
            $result['resultType'] = 'complete';
            break;
        case 'tools/list':
            $result = ['tools' => mcp_tools()];
            break;
        case 'tools/call':
            $call = mcp_call_tool($params);
            if (isset($call['error'])) {
                return [200, mcp_error($id, $call['error'][0], $call['error'][1])];
            }
            $result = $call['result'];
            break;
        default:
            // HTTP 200: legacy clients read a 404 as "session expired" and would start over.
            return [200, mcp_error($id, ERR_METHOD_NOT_FOUND, 'Method not found: ' . mcp_clip($method, 100))];
    }
    return [200, ['jsonrpc' => '2.0', 'id' => $id, 'result' => $result]];
}

function mcp_server_info($withDetails)
{
    $info = ['name' => SERVER_NAME, 'version' => SERVER_VERSION];
    if ($withDetails) {
        $info['title'] = SERVER_TITLE;
        $info['description'] = SERVER_DESCRIPTION;
        $info['websiteUrl'] = SITE_URL;
    }
    return $info;
}

function mcp_discover_result()
{
    return [
        'supportedVersions' => array_merge(MODERN_VERSIONS, LEGACY_VERSIONS),
        'capabilities' => ['tools' => ['listChanged' => false]],
        'instructions' => INSTRUCTIONS,
        'ttlMs' => CACHE_TTL_MS,
        'cacheScope' => 'public',
    ];
}

/* ------------------------------------------------------------------ tools */

function mcp_tools()
{
    $readOnly = ['readOnlyHint' => true, 'destructiveHint' => false, 'idempotentHint' => true, 'openWorldHint' => false];
    $noArgs = ['type' => 'object', 'properties' => new stdClass(), 'additionalProperties' => false];
    $limit = ['type' => 'integer', 'minimum' => 1, 'maximum' => 10, 'default' => 5, 'description' => 'How many results to return (1 to 10).'];
    $tool = function ($name, $title, $description, $schema) use ($readOnly) {
        return ['name' => $name, 'title' => $title, 'description' => $description, 'inputSchema' => $schema,
                'annotations' => $readOnly + ['title' => $title]];
    };
    return [
        $tool('get_institute_info', 'Institute facts and contact',
            'Key facts about Subh Sneh Private ITI, Govind Nagar, Kanpur (Uttar Pradesh, India): recognition (NCVT MIS ITI code, '
            . 'UP SCVT ITI code), address and directions, phone, WhatsApp, email, office hours, principal, facilities, placement '
            . 'and the main web pages.', $noArgs),
        $tool('list_trades', 'Trades and seats',
            'Trades (ITI courses) offered: duration, eligibility, seats for the current session, certificate and the web page of '
            . 'each trade.', $noArgs),
        $tool('get_admission_info', 'Admission, fees and scholarship',
            'How to take admission: session dates, online admission through UP SCVT (ITI code 2728), management seats, '
            . 'eligibility, documents, fees and the UP Government scholarship, with links to the enquiry form and prospectus.', $noArgs),
        $tool('search_faq', 'Search questions and answers',
            'Search the questions and answers published on the institute website, in English or Hindi (for example "Is Subh '
            . 'Sneh ITI NCVT approved?", "girls admission", "placement" or "documents"). Returns the best matching answers with '
            . 'their source pages.',
            ['type' => 'object', 'properties' => [
                'query' => ['type' => 'string', 'minLength' => 1, 'maxLength' => 200, 'description' => 'A question or keywords, in English or Hindi.'],
                'limit' => $limit,
            ], 'required' => ['query'], 'additionalProperties' => false]),
        $tool('get_latest_notices', 'Latest notices',
            'The newest notices from the institute notice board (admission, exams, results, scholarship, placement and events).',
            ['type' => 'object', 'properties' => ['limit' => $limit], 'additionalProperties' => false]),
    ];
}

/** @return array ['result' => CallToolResult] or ['error' => [code, message]] */
function mcp_call_tool(array $params)
{
    $name = $params['name'] ?? null;
    if (!is_string($name) || $name === '') {
        return ['error' => [ERR_INVALID_PARAMS, 'Invalid params: name is required']];
    }
    $args = (isset($params['arguments']) && is_array($params['arguments'])) ? $params['arguments'] : [];
    $data = mcp_data();
    switch ($name) {
        case 'get_institute_info':
            $text = mcp_tool_institute($data);
            break;
        case 'list_trades':
            $text = mcp_tool_trades($data);
            break;
        case 'get_admission_info':
            $text = mcp_tool_admission($data);
            break;
        case 'search_faq':
            $query = $args['query'] ?? null;
            if (!is_string($query) || trim($query) === '') {
                return mcp_tool_result('Please give a question or keywords in "query".', true);
            }
            $text = mcp_tool_search($data, mcp_clip(trim($query), 200), mcp_limit($args));
            break;
        case 'get_latest_notices':
            $text = mcp_tool_notices(mcp_limit($args));
            break;
        default:
            return ['error' => [ERR_INVALID_PARAMS, 'Unknown tool: ' . mcp_clip($name, 100)]];
    }
    if ($text === null) {
        return mcp_tool_result('This information is not available right now. Please see ' . SITE_URL . ' or call ' . PHONE . '.', true);
    }
    return mcp_tool_result($text, false);
}

function mcp_tool_result($text, $isError)
{
    return ['result' => ['content' => [['type' => 'text', 'text' => $text]], 'isError' => $isError]];
}

function mcp_limit(array $args)
{
    $v = $args['limit'] ?? 5;
    if (is_float($v) && floor($v) === $v) {
        $v = (int) $v;
    } elseif (is_string($v) && ctype_digit($v)) {
        $v = (int) $v;
    }
    return is_int($v) ? max(1, min(10, $v)) : 5;
}

function mcp_data()
{
    static $data = null;
    if ($data === null) {
        $raw = @file_get_contents(__DIR__ . '/mcp-data.json');
        $decoded = is_string($raw) ? json_decode($raw, true) : null;
        $data = is_array($decoded) ? $decoded : [];
    }
    return $data;
}

function mcp_tool_institute(array $d)
{
    if (empty($d['facts']) || !is_array($d['facts'])) {
        return null;
    }
    $out = ['# Subh Sneh Private ITI, Kanpur', '', (string) ($d['summary'] ?? ''), '', '## Key facts'];
    foreach ($d['identifiers'] ?? [] as $i) {
        $out[] = '- ' . $i['name'] . ': ' . $i['value'];
    }
    foreach ($d['facts'] as $fact) {
        $out[] = '- ' . $fact;
    }
    $out[] = '';
    $out[] = '## Main pages';
    foreach ($d['links'] ?? [] as $l) {
        $out[] = '- ' . $l['title'] . ': ' . $l['url'] . (($l['note'] ?? '') !== '' ? ' (' . $l['note'] . ')' : '');
    }
    return implode("\n", $out) . mcp_source($d, SITE_URL);
}

function mcp_tool_trades(array $d)
{
    if (empty($d['trades']) || !is_array($d['trades'])) {
        return null;
    }
    $out = ['# Trades at Subh Sneh Private ITI' . (($d['session'] ?? '') !== '' ? ' (seats for the ' . $d['session'] . ' session)' : '')];
    $labels = ['duration' => 'Duration', 'eligibility' => 'Eligibility', 'seats' => 'Seats', 'certificate' => 'Certificate'];
    foreach ($d['trades'] as $t) {
        $out[] = '';
        $out[] = '## ' . $t['name'];
        foreach ($labels as $key => $label) {
            if (($t[$key] ?? '') !== '') {
                $out[] = '- ' . $label . ': ' . $t[$key];
            }
        }
        if (($t['description'] ?? '') !== '') {
            $out[] = '- About: ' . $t['description'];
        }
        $out[] = '- Page: ' . $t['url'];
    }
    return implode("\n", $out) . mcp_source($d, SITE_URL);
}

function mcp_tool_admission(array $d)
{
    $a = $d['admission'] ?? null;
    if (!is_array($a) || empty($a['faqs'])) {
        return null;
    }
    $out = ['# Admission at Subh Sneh Private ITI', '', (string) ($a['summary'] ?? '')];
    foreach ($a['faqs'] as $f) {
        $out[] = '';
        $out[] = '## ' . $f['q'];
        $out[] = $f['a'];
    }
    $out[] = '';
    $out[] = '## Links';
    foreach ($a['links'] ?? [] as $l) {
        $out[] = '- ' . $l['title'] . ': ' . $l['url'];
    }
    return implode("\n", $out) . mcp_source($d, $a['page'] ?? SITE_URL);
}

function mcp_tool_search(array $d, $query, $limit)
{
    if (empty($d['faqs']) || !is_array($d['faqs'])) {
        return null;
    }
    $lang = preg_match('/\p{Devanagari}/u', $query) ? 'hi' : 'en';
    $tokens = array_values(array_diff(mcp_tokens($query), mcp_stopwords()));
    $phrase = implode(' ', $tokens);
    $scored = [];
    foreach ([$lang, null] as $pass) { // same language first, then any language
        foreach ($d['faqs'] as $i => $f) {
            if ($pass !== null && ($f['lang'] ?? 'en') !== $pass) {
                continue;
            }
            $q = ' ' . implode(' ', mcp_tokens($f['q'])) . ' ';
            $a = ' ' . implode(' ', mcp_tokens($f['a'])) . ' ';
            $score = ($phrase !== '' && strpos($q, $phrase) !== false) ? 5 : 0;
            foreach ($tokens as $t) {
                $score += (strpos($q, $t) !== false) ? 3 : ((strpos($a, $t) !== false) ? 1 : 0);
            }
            if ($score > 0) {
                $scored[$i] = $score;
            }
        }
        if ($scored) {
            break;
        }
    }
    uksort($scored, function ($x, $y) use ($scored) { // best score first; equal scores keep the website order
        return ($scored[$y] <=> $scored[$x]) ?: ($x <=> $y);
    });
    $hits = array_slice(array_keys($scored), 0, $limit);
    if ($hits) {
        $out = ['Answers from subhsnehiti.com for "' . $query . '":'];
    } else {
        $out = ['No close match for "' . $query . '". These are the most asked questions:'];
        foreach ($d['faqs'] as $i => $f) {
            if (($f['lang'] ?? 'en') === $lang && count($hits) < $limit) {
                $hits[] = $i;
            }
        }
    }
    foreach ($hits as $n => $i) {
        $f = $d['faqs'][$i];
        $out[] = '';
        $out[] = ($n + 1) . '. ' . $f['q'];
        $out[] = $f['a'];
        $out[] = 'Source: ' . $f['url'];
    }
    return implode("\n", $out);
}

function mcp_tool_notices($limit)
{
    $path = __DIR__ . '/data/notices.csv';
    $fh = is_readable($path) ? @fopen($path, 'rb') : false;
    $rows = [];
    if ($fh !== false) {
        $header = fgetcsv($fh, 0, ',', '"', '');
        if (is_array($header)) {
            $header = array_map(function ($c) {
                return strtolower(trim(preg_replace('/^\xEF\xBB\xBF/', '', (string) $c)));
            }, $header);
            while (count($rows) < 500 && ($r = fgetcsv($fh, 0, ',', '"', '')) !== false) {
                $row = [];
                foreach ($header as $n => $col) {
                    $row[$col] = isset($r[$n]) ? trim((string) $r[$n]) : '';
                }
                if (($row['title'] ?? '') !== '') {
                    $rows[] = $row;
                }
            }
        }
        fclose($fh);
    }
    if (!$rows) {
        return 'There are no notices on the notice board right now. See ' . SITE_URL . ' for the latest updates.';
    }
    usort($rows, function ($x, $y) {
        return strcmp($y['date'] ?? '', $x['date'] ?? '');
    });
    $out = ['Latest notices from the Subh Sneh ITI notice board (newest first):'];
    foreach (array_slice($rows, 0, $limit) as $n => $r) {
        $out[] = '';
        $label = implode(' · ', array_filter([$r['date'] ?? '', $r['tag'] ?? ''], 'strlen'));
        $out[] = ($n + 1) . '. ' . ($label !== '' ? $label . ': ' : '') . $r['title'];
        if (($r['details'] ?? '') !== '') {
            $out[] = $r['details'];
        }
        $link = $r['link'] ?? '';
        if ($link !== '' && preg_match('~^[^\s<>"]+$~', $link)) {
            $out[] = 'More: ' . (preg_match('~^https?://~i', $link) ? $link : SITE_URL . ltrim($link, '/'));
        }
    }
    return implode("\n", $out) . "\n\nNotice board: " . SITE_URL;
}

function mcp_source(array $d, $url)
{
    return "\n\nSource: " . $url . (($d['generated'] ?? '') !== '' ? ' (updated ' . $d['generated'] . ')' : '')
        . '. Please confirm fees and dates on ' . PHONE . '.';
}

/** Lower-case words; keeps Devanagari vowel signs (\p{M}) inside words. */
function mcp_tokens($text)
{
    $text = function_exists('mb_strtolower') ? mb_strtolower((string) $text, 'UTF-8') : strtolower((string) $text);
    $words = preg_split('/[^\p{L}\p{M}\p{N}]+/u', $text, -1, PREG_SPLIT_NO_EMPTY);
    return is_array($words) ? $words : [];
}

function mcp_stopwords()
{
    return ['a', 'an', 'the', 'is', 'are', 'was', 'be', 'of', 'in', 'on', 'at', 'for', 'to', 'and', 'or', 'what', 'which', 'who',
        'how', 'when', 'where', 'why', 'does', 'do', 'did', 'i', 'me', 'my', 'we', 'you', 'your', 'it', 'its', 'this', 'that',
        'there', 'can', 'could', 'will', 'would', 'should', 'about', 'with', 'from', 'by', 'any', 'have', 'has', 'get', 'tell',
        'please', 'subh', 'sneh', 'iti', 'institute', 'kanpur',
        'क्या', 'है', 'हैं', 'में', 'की', 'का', 'के', 'को', 'से', 'और', 'कैसे', 'कब', 'कहाँ', 'कौन', 'शुभ', 'स्नेह', 'आईटीआई'];
}

/* ------------------------------------------------------------------ helpers */

function mcp_error($id, $code, $message)
{
    return ['jsonrpc' => '2.0', 'id' => $id, 'error' => ['code' => $code, 'message' => $message]];
}

function mcp_unsupported($id, $requested)
{
    return ['jsonrpc' => '2.0', 'id' => $id, 'error' => [
        'code' => ERR_UNSUPPORTED_VERSION,
        'message' => 'Unsupported protocol version',
        'data' => ['supported' => array_merge(MODERN_VERSIONS, LEGACY_VERSIONS), 'requested' => mcp_clip((string) $requested, 50)],
    ]];
}

function mcp_json($status, array $headers, $payload)
{
    $headers['Content-Type'] = 'application/json';
    $json = json_encode($payload, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE);
    return [$status, $headers, $json === false ? '{}' : $json];
}

/** Decodes the "=?base64?...?=" form that clients use for header values outside plain ASCII. */
function mcp_header_value($value)
{
    if (strlen($value) >= 11 && substr($value, 0, 9) === '=?base64?' && substr($value, -2) === '?=') {
        $decoded = base64_decode(substr($value, 9, -2), true);
        return $decoded === false ? null : $decoded;
    }
    return $value;
}

function mcp_valid_origin($origin)
{
    return $origin === 'null' || preg_match('~^https?://(\[[0-9A-Fa-f:.]+\]|[A-Za-z0-9.-]+)(:[0-9]{1,5})?$~', $origin) === 1;
}

function mcp_is_list(array $a)
{
    return $a === [] || array_keys($a) === range(0, count($a) - 1);
}

function mcp_clip($s, $max)
{
    $s = (string) $s;
    if (function_exists('mb_substr')) {
        return mb_strlen($s, 'UTF-8') > $max ? mb_substr($s, 0, $max, 'UTF-8') . '…' : $s;
    }
    return strlen($s) > $max ? substr($s, 0, $max) . '...' : $s;
}

function mcp_quote($s)
{
    return "'" . mcp_clip($s, 80) . "'";
}
