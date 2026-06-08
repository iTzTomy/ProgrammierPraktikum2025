### *F1: `python m_requests.py do_get https://community.unbounce.com unbounce`*

**Redirect:** `community.unbounce.com` wird auf `documentation.unbounce.com` umgelenkt. 

**Bot-Schutz:** Status **403** statt 200, an `Server: cloudflare` und `cf-mitigated: challenge` erkennbar. Das Skript bekommt nur die Cloudflare-Challenge-Seite, kein echter Inhalt.

```
$ python m_requests.py do_get https://community.unbounce.com unbounce
Status: 403
received 9569 characters for https://documentation.unbounce.com/hc/en-us
Encoding: UTF-8
Headers:
        Date:   Tue, 02 Jun 2026 19:12:56 GMT
        Content-Type:   text/html; charset=UTF-8
        Transfer-Encoding:      chunked
        Connection:     close
        accept-ch:      Sec-CH-UA-Bitness, Sec-CH-UA-Arch, Sec-CH-UA-Full-Version, Sec-CH-UA-Mobile, Sec-CH-UA-Model, Sec-CH-UA-Platform-Version, Sec-CH-UA-Full-Version-List, Sec-CH-UA-Platform, Sec-CH-UA, UA-Bitness, UA-Arch, UA-Full-Version, UA-Mobile, UA-Model, UA-Platform-Version, UA-Platform, UA
        cf-mitigated:   challenge
        critical-ch:    Sec-CH-UA-Bitness, Sec-CH-UA-Arch, Sec-CH-UA-Full-Version, Sec-CH-UA-Mobile, Sec-CH-UA-Model, Sec-CH-UA-Platform-Version, Sec-CH-UA-Full-Version-List, Sec-CH-UA-Platform, Sec-CH-UA, UA-Bitness, UA-Arch, UA-Full-Version, UA-Mobile, UA-Model, UA-Platform-Version, UA-Platform, UA
        cross-origin-embedder-policy:   require-corp
        cross-origin-opener-policy:     same-origin
        cross-origin-resource-policy:   same-origin
        origin-agent-cluster:   ?1
        permissions-policy:     accelerometer=(),browsing-topics=(),camera=(),clipboard-read=(),clipboard-write=(),geolocation=(),gyroscope=(),hid=(),interest-cohort=(),magnetometer=(),microphone=(),payment=(),publickey-credentials-get=(),screen-wake-lock=(),serial=(),sync-xhr=(),usb=(),xr-spatial-tracking=(self)
        referrer-policy:        same-origin
        server-timing:  chlray;desc="a058c5be1f1534b9"
        content-security-policy:        default-src 'none'; script-src 'nonce-9quELnlmfnkfQLMSawNZge' 'unsafe-eval' https://challenges.cloudflare.com; script-src-attr 'none'; style-src 'unsafe-inline'; img-src 'self' https://challenges.cloudflare.com; connect-src 'self' https://challenges.cloudflare.com; frame-src 'self' https://challenges.cloudflare.com blob:; child-src 'self' https://challenges.cloudflare.com blob:; worker-src blob:; form-action http: https:; base-uri 'self'
        Cache-Control:  private, max-age=0, no-store, no-cache, must-revalidate, post-check=0, pre-check=0
        Expires:        Thu, 01 Jan 1970 00:00:01 GMT
        Set-Cookie:     __cf_bm=tDcVADBE8_XniAsllIOVr.F23zsLHwCBsLPZFDzyyHA-1780427576-1.0.1.1-pBCBC1l5nUZOuNghDdXHvmH4CXgp8BYD9x6MfzkEDGuzSSDDqlGImUE5SL1DuChW8SQQmC3W4Nupj8yYMIJJyfzseAsa7Xe2W2IURDNFqWs; path=/; expires=Tue, 02-Jun-26 19:42:56 GMT; domain=.documentation.unbounce.com; HttpOnly; Secure; SameSite=None
        Report-To:      {"endpoints":[{"url":"https:\/\/a.nel.cloudflare.com\/report\/v4?s=SNnoB9lzsrPbq6MSypGn7RllptGuBd7KmlM71e%2FuvI0fjh2X01ewcMLWCX%2FXgLlXWbvUIk2%2BQQ3i55kxCA40GT8zjKBLU8q7JgXQ2yZ10G%2BfpyVEitXkSthr9FkWcUrj693Dgz5LvWNYXr%2FE"}],"group":"cf-nel","max_age":604800}
        NEL:    {"success_fraction":0.01,"report_to":"cf-nel","max_age":604800}
        Vary:   Accept-Encoding
        Server: cloudflare
        CF-RAY: a058c5be1f1534b9-TXL
        Content-Encoding:       gzip
search for 'unbounce':
unbounce.com',fa:"\/hc\/en-us?__cf_chl_f_tk=ZwrJ6VJNT8LS3GDPc_58qRhHXhlS1GfWvmSi5Y281wQ-1780427576-1.0.1.1-v_DG2tZRXBsxAXemh7wbU8VOp16EPp2ZGD8FyT_3a4c",md: 'uEPkF4G5lOk92U9JWz2rpeTAsh7eZ8dekxBBUsmeypQ-1780427576-1.2.1.1-VCqRKVUo.14sXfNBI3_UTsisbkn3dE
```

---

### *F2: `python m_requests.py do_get https://amazon.de Amazon` im Gegensatz zu `python m_requests.py do_get https://amazon.de/laskdjfasdf Amazon`*

Die normale Amazon-Seite liefert `503` (auch wenn sie inhaltlich existiert), während eine nicht existierende Seite (`/laskdjfasdf`) korrekt `404` zurückgibt.


```
$ python m_requests.py do_get https://amazon.de Amazon
Status: 503
received 5104 characters for https://www.amazon.de/
Encoding: ISO-8859-1
Headers:
        Content-Type:   text/html
        Transfer-Encoding:      chunked
        Connection:     keep-alive
        Date:   Tue, 02 Jun 2026 19:14:30 GMT
        content-encoding:       gzip
        strict-transport-security:      max-age=47474747; includeSubDomains; preload
        server: Server
        vary:   Accept-Encoding,User-Agent
        Via:    1.1 053f364bce5ed5da28d7531f0fc704d6.cloudfront.net (CloudFront)
        Alt-Svc:        h3=":443"; ma=86400
search for 'Amazon':
Amazon.de</title>
<meta name="viewport" content="width=device-width">
<link rel="stylesheet" href="https://images-na.ssl-images-amazon.com/images/G/01/AUIClients/AmazonUI-3c913031596ca78a3768f4e934b1cc02ce238101.secure.min._V1_.css">
<script>

if (tr
```

```
$ python m_requests.py do_get https://amazon.de/laskdjfasdf Amazon
Status: 404
received 2299 characters for https://www.amazon.de/laskdjfasdf
Encoding: UTF-8
Headers:
        Content-Type:   text/html;charset=UTF-8
        Transfer-Encoding:      chunked
        Connection:     keep-alive
        Date:   Tue, 02 Jun 2026 19:14:34 GMT
        server: Server
        accept-ch:      ect,rtt,downlink,device-memory,sec-ch-device-memory,viewport-width,sec-ch-viewport-width,dpr,sec-ch-dpr,sec-ch-ua-full-version-list,sec-ch-ua-platform,sec-ch-ua-platform-version
        content-security-policy:        upgrade-insecure-requests;report-uri https://metrics.media-amazon.com/
        cache-control:  no-cache
        accept-ch-lifetime:     86400
        content-security-policy-report-only:    default-src 'self' blob: https: data: mediastream: 'unsafe-eval' 'unsafe-inline';report-uri https://metrics.media-amazon.com/
        content-encoding:       gzip
        expires:        -1
        pragma: no-cache
        strict-transport-security:      max-age=47474747; includeSubDomains; preload
        vary:   Accept-Encoding,User-Agent
        Via:    1.1 bc0033ca978d634b0b80a78a93b99fba.cloudfront.net (CloudFront)
        Alt-Svc:        h3=":443"; ma=86400
search for 'Amazon':
Amazon-Daten zu sprechen, wenden Sie sich bitte an api-services-support@amazon.com.

Weitere Informationen über die Migration zu unseren APIs finden Sie in unseren Marketplace APIs unter https://developer.amazonservices.com/ref=rm_5_sv bzw. in unsere
```
