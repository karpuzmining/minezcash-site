/* Google Analytics 4 loader for minezcash.org.
 *
 * Leave MEASUREMENT_ID empty and nothing is loaded (the default).
 * When Ryan supplies a G- ID, put it in the string below and deploy.
 * IP anonymization is on; ads / Google signals stay off.
 */
const MEASUREMENT_ID = '';

(function () {
  if (typeof MEASUREMENT_ID !== 'string' || !/^G-[A-Z0-9]+$/.test(MEASUREMENT_ID)) {
    return;
  }

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;

  gtag('js', new Date());
  gtag('consent', 'default', {
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
    analytics_storage: 'granted'
  });
  gtag('config', MEASUREMENT_ID, {
    anonymize_ip: true,
    allow_google_signals: false,
    allow_ad_personalization_signals: false
  });

  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(MEASUREMENT_ID);
  document.head.appendChild(s);
})();
