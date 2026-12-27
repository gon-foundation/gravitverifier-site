<?php
// Step 2: confirm the address, assign a place in the queue, send the welcome mail.
require __DIR__ . '/waitlist_lib.php';
$t = (string)($_GET['t'] ?? '');
if (!preg_match('/^[0-9a-f]{32}$/', $t)) { header('Location: /?confirmed=0#start'); exit; }
$res = wl_locked(function (array $rows) use ($t) {
    $confirmed = 0;
    foreach ($rows as $r) { if ($r[4] === 'confirmed') { $confirmed++; } }
    foreach ($rows as $i => $r) {
        if (hash_equals($r[5], $t)) {
            if ($r[4] === 'confirmed') { return [['pos' => (int)$r[7], 'new' => false, 'email' => $r[1], 'interest' => $r[2]], null]; }
            $rows[$i][4] = 'confirmed'; $rows[$i][6] = gmdate('Y-m-d\TH:i:s\Z'); $rows[$i][7] = (string)($confirmed + 1);
            return [['pos' => $confirmed + 1, 'new' => true, 'email' => $r[1], 'interest' => $r[2]], $rows];
        }
    }
    return [null, null];
});
if (!$res) { header('Location: /?confirmed=0#start'); exit; }
if ($res['new']) {
    $n = $res['pos'];
    wl_mail($res['email'], "Welcome to the Gravit Verifier", <<<TXT
Hello,

welcome, and thank you for joining us.

What happens next:

* Your free API key comes in a separate email in a moment. Start here: https://gravitverifier.space/docs/
* Need more than 1,000 calls a month? Pro and Enterprise, paid in Bitcoin: https://gravitverifier.space/docs/#buy
* You can also try the verifier in your browser: https://gravitverifier.space/sandbox/
* The verifier is open source, so anyone can check how it decides: https://github.com/gon-foundation/verifier

We write only when it is worth your time: important changes and major releases. We never share your address.

Do you have a question or an idea? Simply reply to this email. A person reads every message.

You can ask us to delete your address at any time: reply with the word "remove".

With gratitude,
Alex Konviser
Founder, Gravit Open Network Foundation
Zurich, Switzerland
https://gravitverifier.space
TXT);
    try { if ($k = wl_issue_key($res['email'])) { wl_key_mail($res['email'], $k[0], $k[1]); } }
    catch (Throwable $e) { error_log('gravit key issue failed: ' . $e->getMessage()); }
    wl_mail(WL_FROM, "New user confirmed (No. $n)", "A new address confirmed and received a free API key (No. $n).\nThe list is in ~/waitlist/gravitverifier.csv on the server.");
}
header('Location: /?confirmed=' . $res['pos'] . '#start');
