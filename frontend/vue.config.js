module.exports = {
  configureWebpack: {
    entry: './src/main.js'
  },

  chainWebpack: (config) => {
    config.module
      .rule("vue")
      .use("vue-loader")
      .loader("vue-loader")
      .tap((options) => {
        return options;
      });
  },


  publicPath: '/',


  devServer: {
    historyApiFallback: true,
  },

  // Ensure PWA support (if using vue-cli-plugin-pwa)
  pwa: {
    manifestPath: 'manifest.json', // default is fine
    workboxPluginMode: 'GenerateSW', // optional
  }
};
