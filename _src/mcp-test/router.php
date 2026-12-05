<?php
// Router for `php -S`: stands in for the .htaccess rules that matter to the MCP server.
$path = (string) parse_url((string) $_SERVER['REQUEST_URI'], PHP_URL_PATH);
$root = rtrim((string) $_SERVER['DOCUMENT_ROOT'], '/');
if ($path === '/mcp' || $path === '/mcp/server-card') {        // RewriteRule ^mcp$ / ^mcp/server-card$ -> mcp.php
    $_SERVER['SCRIPT_FILENAME'] = $root . '/mcp.php';
    require $root . '/mcp.php';
    return true;
}
$static = ['/.well-known/mcp/server-card.json' => 'application/json', '/.well-known/ai-catalog.json' => 'application/ai-catalog+json'];
if (isset($static[$path])) {                                      // the 4e headers (already checked on Apache)
    header('Content-Type: ' . $static[$path]);
    header('Access-Control-Allow-Origin: *');
    header('Cache-Control: public, max-age=3600');
    readfile($root . $path);
    return true;
}
return false;
