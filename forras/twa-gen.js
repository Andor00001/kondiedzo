const { TwaManifest, TwaGenerator, ConsoleLog } = require('@bubblewrap/core');
(async () => {
  const m = new TwaManifest({
    packageId: 'hu.kondiedzo.app', host: 'kondiedzo.hu', name: 'Kondiedző', launcherName: 'Kondiedző',
    display: 'standalone', themeColor: '#0E0D0C', themeColorDark: '#0E0D0C', navigationColor: '#0E0D0C', navigationColorDark: '#0E0D0C',
    navigationDividerColor: '#0E0D0C', navigationDividerColorDark: '#0E0D0C', backgroundColor: '#F3EFE8',
    enableNotifications: false, startUrl: '/#edzes',
    iconUrl: 'http://localhost:8765/icons/icon-512.png', maskableIconUrl: 'http://localhost:8765/icons/maskable-512.png',
    splashScreenFadeOutDuration: 300, signingKey: { path: './kondiedzo.keystore', alias: 'kondiedzo' },
    appVersionName: '1.0.0', appVersionCode: 1, shortcuts: [], generatorApp: 'bubblewrap-cli',
    fallbackType: 'customtabs', features: {}, alphaDependencies: { enabled: false },
    enableSiteSettingsShortcut: true, isChromeOSOnly: false, isMetaQuest: false, fullScopeUrl: 'https://kondiedzo.hu/', minSdkVersion: 21, orientation: 'portrait', fingerprints: [], additionalTrustedOrigins: [], retainedBundles: [], protocolHandlers: [], fileHandlers: [], launchHandlerClientMode: '', displayOverride: [],
  });
  await new TwaGenerator().createTwaProject('./android', m, new ConsoleLog('gen'));
  await m.saveToFile('./android/twa-manifest.json');
  console.log('done');
})().catch(e => { console.error(e); process.exit(1); });
