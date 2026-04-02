import request from '../utils/request'

// 注册
export function registerApi(data) {
  return request({
    url: '/api/v1/auth/register',
    method: 'post',
    data
  })
}

// 登录 (注意：登录是 Form Data 格式，不是 JSON)
export function loginApi(data) {
  // 把对象转成 FormData
  const formData = new FormData()
  formData.append('username', data.username)
  formData.append('password', data.password)
  
  return request({
    url: '/api/v1/auth/login',
    method: 'post',
    data: formData,
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}

// 获取当前用户信息
export function getMeApi() {
  return request({
    url: '/api/v1/auth/me',
    method: 'get'
  })
}