<template>
  <div>
    <h1 style="color: red; font-size: 48px; text-align: center; margin-top: 100px;">TEST PAGE</h1>
    <p style="color: blue; font-size: 24px; text-align: center;">This is a test page</p>
    <div style="display: flex; justify-content: center; margin-top: 50px;">
      <table border="1" style="border-collapse: collapse;">
        <thead>
          <tr>
            <th style="padding: 10px;">Name</th>
            <th style="padding: 10px;">Value</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 10px;">Test</td>
            <td style="padding: 10px;">Data</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
export default {
  name: 'TestPage'
}
</script>