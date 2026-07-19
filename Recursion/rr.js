count = 0
function r(){
    console.log("mqt");
    count++
    if(count>4)
        return
    r()
    
}
r()